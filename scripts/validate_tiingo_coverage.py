"""Read-only Tiingo REST coverage probe. Never prints or persists the API token."""
from __future__ import annotations

import argparse
import csv
import json
import os
import sys
import time
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
API_ROOT = "https://api.tiingo.com"
DEFAULT_ALLOCATION = ROOT / "portfolio_allocation.csv"
MIN_REQUEST_INTERVAL_SECONDS = 12.0
_LAST_REQUEST_MONOTONIC: float | None = None


def load_market_symbols(path: Path = DEFAULT_ALLOCATION) -> tuple[list[str], str]:
    """Read market symbols from the current portfolio allocation file."""
    equities: list[str] = []
    crypto_pair = ""
    with path.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            ticker = str(row.get("Ticker", "")).strip().upper()
            if not ticker or ticker in {"CASH", "CASHUSD", "CASH USD"}:
                continue
            if ticker in {"BTC", "BTCUSD"}:
                crypto_pair = "btcusd"
            else:
                equities.append(ticker)
    return equities, crypto_pair


def _get_json(path: str, token: str, timeout: int = 20) -> Any:
    """Issue sequential requests with conservative pacing to avoid provider 429s."""
    global _LAST_REQUEST_MONOTONIC
    now = time.monotonic()
    if _LAST_REQUEST_MONOTONIC is not None:
        wait = MIN_REQUEST_INTERVAL_SECONDS - (now - _LAST_REQUEST_MONOTONIC)
        if wait > 0:
            time.sleep(wait)
    request = Request(
        API_ROOT + path,
        headers={
            "Authorization": f"Token {token}",
            "Accept": "application/json",
            "Content-Type": "application/json",
        },
        method="GET",
    )
    for attempt in range(4):
        now = time.monotonic()
        if _LAST_REQUEST_MONOTONIC is not None:
            wait = MIN_REQUEST_INTERVAL_SECONDS - (now - _LAST_REQUEST_MONOTONIC)
            if wait > 0:
                time.sleep(wait)
        try:
            with urlopen(request, timeout=timeout) as response:
                payload = json.loads(response.read().decode("utf-8"))
            _LAST_REQUEST_MONOTONIC = time.monotonic()
            return payload
        except HTTPError as exc:
            _LAST_REQUEST_MONOTONIC = time.monotonic()
            retryable = exc.code == 429 or 500 <= exc.code < 600
            if not retryable or attempt == 3:
                raise
            retry_after = exc.headers.get("Retry-After") if exc.headers else None
            try:
                delay = max(float(retry_after), MIN_REQUEST_INTERVAL_SECONDS) if retry_after else 65.0 * (attempt + 1)
            except (TypeError, ValueError):
                delay = 65.0 * (attempt + 1)
            time.sleep(delay)
            # The retry delay itself satisfies the normal request-spacing rule.
            _LAST_REQUEST_MONOTONIC = time.monotonic() - MIN_REQUEST_INTERVAL_SECONDS
        except Exception:
            _LAST_REQUEST_MONOTONIC = time.monotonic()
            raise


def _first_record(payload: Any) -> dict[str, Any]:
    if isinstance(payload, list):
        return payload[0] if payload and isinstance(payload[0], dict) else {}
    return payload if isinstance(payload, dict) else {}


def _valid_ohlc_rows(payload: Any) -> int:
    if isinstance(payload, dict) and "priceData" in payload:
        payload = payload["priceData"]
    rows = payload if isinstance(payload, list) else [payload] if isinstance(payload, dict) else []
    valid = 0
    for row in rows:
        if not isinstance(row, dict):
            continue
        try:
            values = [float(row[k]) for k in ("open", "high", "low", "close")]
        except (KeyError, TypeError, ValueError):
            continue
        o, h, l, c = values
        if all(v > 0 for v in values) and h >= max(o, l, c) and l <= min(o, h, c):
            valid += 1
    return valid


def _valid_ohlc_date_bounds(payload: Any) -> tuple[str | None, str | None]:
    """Return first/last valid OHLC dates without exposing any market prices."""
    if isinstance(payload, dict) and "priceData" in payload:
        payload = payload["priceData"]
    rows = payload if isinstance(payload, list) else [payload] if isinstance(payload, dict) else []
    dates: list[str] = []
    for row in rows:
        if not isinstance(row, dict):
            continue
        try:
            values = [float(row[k]) for k in ("open", "high", "low", "close")]
            o, h, l, c = values
            if not (all(v > 0 for v in values) and h >= max(o, l, c) and l <= min(o, h, c)):
                continue
            raw_date = row.get("date")
            if not isinstance(raw_date, str):
                continue
            parsed = datetime.fromisoformat(raw_date.replace("Z", "+00:00"))
            dates.append(parsed.date().isoformat())
        except (KeyError, TypeError, ValueError):
            continue
    return (min(dates), max(dates)) if dates else (None, None)


def _positive(value: Any) -> bool:
    try:
        return float(value) > 0
    except (TypeError, ValueError):
        return False


def _valid_timestamp(value: Any) -> bool:
    """Require a parseable ISO timestamp with an explicit timezone."""
    if not isinstance(value, str) or not value.strip():
        return False
    try:
        parsed = datetime.fromisoformat(value.strip().replace("Z", "+00:00"))
    except ValueError:
        return False
    return parsed.tzinfo is not None and parsed.utcoffset() is not None


def _crypto_price_record(quote: dict[str, Any]) -> dict[str, Any]:
    """Normalize Tiingo's documented priceData object and list-shaped variants."""
    price_data = quote.get("priceData")
    if isinstance(price_data, dict):
        return price_data
    if isinstance(price_data, list):
        return _first_record(price_data)
    return {}


def _expected_daily_gaps(dates: list[str]) -> dict[str, Any]:
    """Compare observed BTC dates with every UTC calendar day in the observed span."""
    normalized = sorted({date.fromisoformat(value).isoformat() for value in dates})
    if not normalized:
        return {
            "expected_daily_dates": 0,
            "missing_daily_dates": 0,
            "missing_date_ranges": [],
            "daily_calendar_complete": False,
        }
    first = date.fromisoformat(normalized[0])
    last = date.fromisoformat(normalized[-1])
    expected_count = (last - first).days + 1
    observed = set(normalized)
    missing = [
        (first + timedelta(days=offset)).isoformat()
        for offset in range(expected_count)
        if (first + timedelta(days=offset)).isoformat() not in observed
    ]
    ranges: list[dict[str, str]] = []
    for missing_day in missing:
        current = date.fromisoformat(missing_day)
        if ranges and date.fromisoformat(ranges[-1]["end"]) + timedelta(days=1) == current:
            ranges[-1]["end"] = missing_day
        else:
            ranges.append({"start": missing_day, "end": missing_day})
    return {
        "expected_daily_dates": expected_count,
        "missing_daily_dates": len(missing),
        "missing_date_ranges": ranges,
        "daily_calendar_complete": not missing,
    }


def _btc_history_status(
    unique_dates: list[str],
    duplicate_groups: int,
    conflicting_duplicate_groups: int,
    freshness_pass: bool,
) -> tuple[str, bool]:
    """Classify historical coverage separately from current-quote coverage."""
    if not unique_dates:
        return "no_history_in_requested_window", False
    calendar_complete = _expected_daily_gaps(unique_dates)["daily_calendar_complete"]
    if not calendar_complete and duplicate_groups:
        status = "available_with_calendar_gaps_and_duplicates"
    elif not calendar_complete:
        status = "available_with_missing_utc_days"
    elif duplicate_groups:
        status = "available_with_duplicate_dates"
    elif not freshness_pass:
        status = "available_but_stale"
    else:
        status = "available"
    quality_pass = (
        calendar_complete
        and duplicate_groups == 0
        and conflicting_duplicate_groups == 0
        and freshness_pass
    )
    return status, quality_pass


def _year_windows(start_date: str, end_date: str) -> list[tuple[str, str]]:
    """Partition long daily requests into non-overlapping calendar-year windows."""
    start = date.fromisoformat(start_date)
    end = date.fromisoformat(end_date)
    if end < start:
        raise ValueError("end_date must be on or after start_date")
    windows: list[tuple[str, str]] = []
    cursor = start
    while cursor <= end:
        window_end = min(date(cursor.year, 12, 31), end)
        windows.append((cursor.isoformat(), window_end.isoformat()))
        cursor = window_end + timedelta(days=1)
    return windows


def check_equity(ticker: str, token: str, start_date: str, include_history: bool = False) -> dict[str, Any]:
    result: dict[str, Any] = {"symbol": ticker, "asset_type": "US equity/ETF"}
    try:
        quote = _first_record(_get_json(f"/tiingo/equity/intraday/{ticker}", token))
        result["quote_endpoint"] = "ok" if str(quote.get("ticker", "")).upper() == ticker else "unexpected_payload"
        result["reference_price_available"] = _positive(quote.get("tngoLast")) or _positive(quote.get("lqRefPrice"))
        result["reference_price_field"] = "tngoLast" if _positive(quote.get("tngoLast")) else ("lqRefPrice" if _positive(quote.get("lqRefPrice")) else None)
        result["quote_timestamp"] = quote.get("timestamp")
        result["timestamp_available"] = _valid_timestamp(result["quote_timestamp"])
    except Exception as exc:
        result["quote_endpoint"] = "error"
        result["quote_error"] = f"{type(exc).__name__}: {exc}"

    if include_history:
        try:
            history = _get_json(
                f"/tiingo/daily/{ticker}/prices?{urlencode({'startDate': start_date})}",
                token,
            )
            rows = _valid_ohlc_rows(history)
            first_date, last_date = _valid_ohlc_date_bounds(history)
            result["valid_daily_ohlc_rows"] = rows
            result["first_valid_daily_date"] = first_date
            result["last_valid_daily_date"] = last_date
            result["history_status"] = "available" if rows else "no_history_in_requested_window"
        except Exception as exc:
            result["valid_daily_ohlc_rows"] = 0
            result["history_status"] = "unavailable"
            result["history_error"] = f"{type(exc).__name__}: {exc}"

    result["coverage_pass"] = (
        result.get("quote_endpoint") == "ok"
        and result.get("reference_price_available") is True
        and result.get("timestamp_available") is True
    )
    return result


def check_crypto(pair: str, token: str, start_date: str, include_history: bool = False) -> dict[str, Any]:
    result: dict[str, Any] = {"symbol": pair, "asset_type": "crypto"}
    try:
        # Request a documented intraday interval so close represents a recent bar,
        # rather than relying on the endpoint default interval.
        query = urlencode({"tickers": pair, "resampleFreq": "5min"})
        result["requested_resample_frequency"] = "5min"
        raw_quote = _get_json(f"/tiingo/crypto/prices?{query}", token)
        quote = _first_record(raw_quote)
        result["response_shape"] = "list" if isinstance(raw_quote, list) else type(raw_quote).__name__
        result["response_fields"] = sorted(quote.keys())
        result["pair_metadata_pass"] = (
            str(quote.get("ticker", "")).lower() == pair
            and str(quote.get("baseCurrency", "")).lower() == "btc"
            and str(quote.get("quoteCurrency", "")).lower() == "usd"
        )
        raw_price_data = quote.get("priceData")
        price_data = _crypto_price_record(quote)
        result["price_data_shape"] = (
            "list" if isinstance(raw_price_data, list)
            else "object" if isinstance(raw_price_data, dict)
            else "missing_or_null" if raw_price_data is None
            else type(raw_price_data).__name__
        )
        result["price_data_fields"] = sorted(price_data.keys())
        result["reference_price_available"] = _positive(price_data.get("close"))
        result["reference_price_field"] = "priceData.close" if result["reference_price_available"] else None
        result["quote_timestamp"] = price_data.get("date")
        result["timestamp_available"] = _valid_timestamp(result["quote_timestamp"])
    except Exception as exc:
        result["pair_metadata_pass"] = False
        result["reference_price_available"] = False
        result["quote_error"] = f"{type(exc).__name__}: {exc}"

    if include_history:
        try:
            # Tiingo's Crypto Prices endpoint accepts startDate/endDate. Request
            # one calendar year at a time so a long response cannot silently
            # stop at an endpoint/plan response-size boundary.
            history_end = datetime.now(timezone.utc).date().isoformat()
            windows = _year_windows(start_date, history_end)
            all_dates: list[str] = []
            date_ohlc: dict[str, tuple[float, float, float, float]] = {}
            duplicate_dates: set[str] = set()
            conflicting_dates: set[str] = set()
            for window_start, window_end in windows:
                hist_query = urlencode({
                    "tickers": pair,
                    "startDate": window_start,
                    "endDate": window_end,
                    "resampleFreq": "1day",
                })
                history = _get_json(f"/tiingo/crypto/prices?{hist_query}", token)
                history_record = _first_record(history)
                crypto_history = history_record.get("priceData") if isinstance(history_record, dict) else None
                rows = crypto_history if isinstance(crypto_history, list) else [crypto_history] if isinstance(crypto_history, dict) else []
                for row in rows:
                    if not isinstance(row, dict):
                        continue
                    try:
                        values = tuple(float(row[k]) for k in ("open", "high", "low", "close"))
                        o, h, l, c = values
                        if not (all(v > 0 for v in values) and h >= max(o, l, c) and l <= min(o, h, c)):
                            continue
                        raw_date = row.get("date")
                        if not isinstance(raw_date, str):
                            continue
                        parsed_date = datetime.fromisoformat(raw_date.replace("Z", "+00:00"))
                        if parsed_date.tzinfo is None or parsed_date.utcoffset() is None:
                            continue
                        day = parsed_date.astimezone(timezone.utc).date().isoformat()
                    except (KeyError, TypeError, ValueError):
                        continue
                    if day in date_ohlc:
                        duplicate_dates.add(day)
                        if date_ohlc[day] != values:
                            conflicting_dates.add(day)
                    else:
                        date_ohlc[day] = values
                    all_dates.append(day)

            unique_dates = sorted(date_ohlc)
            last_date = unique_dates[-1] if unique_dates else None
            freshness_cutoff = (datetime.now(timezone.utc).date() - timedelta(days=2)).isoformat()
            result["valid_daily_ohlc_rows"] = len(all_dates)
            result["unique_daily_dates"] = len(unique_dates)
            result["duplicate_date_groups"] = len(duplicate_dates)
            result["conflicting_duplicate_date_groups"] = len(conflicting_dates)
            result["history_chunks_requested"] = len(windows)
            result["history_requested_end_date"] = history_end
            result["first_valid_daily_date"] = unique_dates[0] if unique_dates else None
            result["last_valid_daily_date"] = last_date
            result["history_freshness_pass"] = bool(last_date and last_date >= freshness_cutoff)
            calendar_check = _expected_daily_gaps(unique_dates)
            result.update(calendar_check)
            history_status, history_quality_pass = _btc_history_status(
                unique_dates,
                len(duplicate_dates),
                len(conflicting_dates),
                result["history_freshness_pass"],
            )
            result["history_status"] = history_status
            result["history_quality_pass"] = history_quality_pass
        except Exception as exc:
            result["valid_daily_ohlc_rows"] = 0
            result["history_status"] = "unavailable"
            result["history_error"] = f"{type(exc).__name__}: {exc}"

    result["coverage_pass"] = (
        result.get("pair_metadata_pass") is True
        and result.get("reference_price_available") is True
        and result.get("timestamp_available") is True
    )
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Tiingo REST coverage for the current portfolio.")
    parser.add_argument("--allocation", type=Path, default=DEFAULT_ALLOCATION)
    parser.add_argument("--start-date", default="2024-01-01")
    parser.add_argument("--symbol", action="append", default=[], help="Explicit symbol; repeat for a fixed research universe. BTCUSD selects Tiingo Crypto Prices. Overrides --allocation.")
    parser.add_argument("--include-history", action="store_true", help="Query optional daily OHLC diagnostics; does not affect current-price coverage.")
    args = parser.parse_args()

    token = os.environ.get("TIINGO_API_KEY", "").strip()
    if not token:
        print("ERROR: set TIINGO_API_KEY in the environment; never pass it as a CLI argument.", file=sys.stderr)
        return 2

    if args.symbol:
        equities = []
        crypto_pair = ""
        for raw_symbol in args.symbol:
            symbol = raw_symbol.strip().upper()
            if symbol in {"BTC", "BTCUSD", "BTC-USD"}:
                crypto_pair = "btcusd"
            elif symbol and symbol not in equities:
                equities.append(symbol)
    else:
        equities, crypto_pair = load_market_symbols(args.allocation)

    results = [check_equity(symbol, token, args.start_date, include_history=args.include_history) for symbol in equities]
    if crypto_pair:
        results.append(check_crypto(crypto_pair, token, args.start_date, include_history=args.include_history))

    summary = {
        "provider": "Tiingo",
        "checked_at_utc": datetime.now(timezone.utc).isoformat(),
        "history_start_date": args.start_date,
        "results": results,
        "coverage_passed": sum(bool(row.get("coverage_pass")) for row in results),
        "coverage_total": len(results),
        "all_passed": bool(results) and all(row.get("coverage_pass") for row in results),
        "notes": [
            "REST current-price coverage probe only; WebSocket delivery/latency soak test remains separate.",
            "ETF history is requested from the specified start date; BTC/USD history is partitioned into calendar-year windows with explicit end dates. Date bounds and duplicate diagnostics are informational, not R1 approval.",
            "Historical OHLC requests are disabled by default; pass --include-history only when explicitly needed.",
            "Current reference-price availability gates symbol coverage; history length is informational and never a minimum eligibility requirement.",
            "Newly listed assets are reported with the history actually returned; 52-week indicators remain unavailable until sufficient observations exist.",
            "Crypto Top-of-Book is intentionally not queried; Crypto Prices is used for BTC reference/last price.",
            "BTC dates are normalized to UTC before comparing observed dates with every expected calendar day between the first and last observations; this checks date gaps but does not establish the provider daily-bar boundary or venue aggregation method.",
            "Crypto daily history is requested in non-overlapping calendar-year windows with explicit startDate/endDate to expose response caps; raw bars are never printed or persisted.",
            "This probe does not authorize trading or validate executable prices.",
        ],
    }
    print(json.dumps(summary, indent=2, default=str))
    return 0 if summary["all_passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
