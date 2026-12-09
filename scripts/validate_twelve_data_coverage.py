"""Twelve Data Basic-plan coverage probe for the revised 19-ETF + BTCUSD universe.

Only coverage metadata is printed. Raw market bars are never logged or persisted.
The Basic plan is intended for personal/internal non-display use.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from datetime import date, datetime, timedelta, timezone
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

API_ROOT = "https://api.twelvedata.com"
ETF_SYMBOLS = (
    "SPY", "IWM", "EFA", "VWO", "QQQ", "VTV", "XLE",
    "SHY", "IEF", "TLT", "TIP", "AGG", "LQD", "HYG", "EMB",
    "GLD", "DBC", "VNQ", "BIL",
)
BTC_SYMBOL = "BTC/USD"
# Diagnostic only: do not add to the frozen universe unless separately approved.
REPLACEMENT_CANDIDATES = ("IEMG",)
ETF_START_DATE = "2007-12-01"
# Keep each response below the provider's 5,000-record ceiling.
ETF_WINDOWS = (
    ("2007-12-01", "2016-12-31"),
    ("2017-01-01", None),
)
BTC_WINDOWS = (
    ("2010-01-01", "2018-12-31"),
    ("2019-01-01", None),
)
MAX_RECORDS_PER_REQUEST = 5000
EXPECTED_ETF_COMMON_START = "2008-01-02"
MIN_REQUEST_INTERVAL_SECONDS = 8.5
_LAST_REQUEST_MONOTONIC: float | None = None


class ProviderRequestError(RuntimeError):
    """Sanitized provider/API error that never contains credentials."""


def _get_json(params: dict[str, str], token: str, timeout: int = 35) -> dict[str, Any]:
    """Fetch one API request with conservative Basic-plan pacing."""
    global _LAST_REQUEST_MONOTONIC
    now = time.monotonic()
    if _LAST_REQUEST_MONOTONIC is not None:
        wait = MIN_REQUEST_INTERVAL_SECONDS - (now - _LAST_REQUEST_MONOTONIC)
        if wait > 0:
            time.sleep(wait)

    query = urlencode(params)
    request = Request(
        f"{API_ROOT}/time_series?{query}",
        headers={
            "Authorization": f"apikey {token}",
            "Accept": "application/json",
            "User-Agent": "portfolio-strategy-lab/research-validation",
        },
        method="GET",
    )
    try:
        with urlopen(request, timeout=timeout) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except HTTPError as exc:
        raise ProviderRequestError(f"HTTP {exc.code}") from None
    except URLError:
        raise ProviderRequestError("network error") from None
    except (UnicodeDecodeError, json.JSONDecodeError):
        raise ProviderRequestError("invalid JSON response") from None
    except TimeoutError:
        raise ProviderRequestError("request timed out") from None
    finally:
        _LAST_REQUEST_MONOTONIC = time.monotonic()

    if not isinstance(payload, dict):
        raise ProviderRequestError("unexpected response shape")
    if payload.get("status") == "error" or "code" in payload and "message" in payload and "values" not in payload:
        code = str(payload.get("code", "unknown"))
        message = str(payload.get("message", "provider error"))[:180]
        raise ProviderRequestError(f"API error {code}: {message}")
    return payload


def _valid_ohlc_rows(values: Any) -> list[dict[str, Any]]:
    if not isinstance(values, list):
        return []
    valid: list[dict[str, Any]] = []
    for row in values:
        if not isinstance(row, dict) or not row.get("datetime"):
            continue
        try:
            datetime.strptime(str(row["datetime"])[:10], "%Y-%m-%d")
            o, h, l, c = [float(row[key]) for key in ("open", "high", "low", "close")]
        except (KeyError, TypeError, ValueError):
            continue
        if (
            all(value > 0 for value in (o, h, l, c))
            and h >= max(o, l, c)
            and l <= min(o, h, c)
        ):
            valid.append(row)
    return valid


def _request_params(symbol: str, start_date: str, end_date: str | None = None) -> dict[str, str]:
    params = {
        "symbol": symbol,
        "interval": "1day",
        "start_date": start_date,
        "adjust": "splits",
        "order": "ASC",
        "format": "JSON",
    }
    if end_date:
        params["end_date"] = end_date
    return params


def _duplicate_ohlc_diagnostics(rows: list[dict[str, Any]]) -> dict[str, int]:
    """Classify repeated dates without exposing any price values."""
    by_date: dict[str, set[tuple[float, float, float, float]]] = {}
    counts: dict[str, int] = {}
    for row in rows:
        day = str(row["datetime"])[:10]
        signature = tuple(float(row[key]) for key in ("open", "high", "low", "close"))
        by_date.setdefault(day, set()).add(signature)
        counts[day] = counts.get(day, 0) + 1

    duplicate_groups = [day for day, count in counts.items() if count > 1]
    conflicting_groups = sum(1 for day in duplicate_groups if len(by_date[day]) > 1)
    identical_excess = sum(
        counts[day] - 1 for day in duplicate_groups if len(by_date[day]) == 1
    )
    return {
        "duplicate_date_groups": len(duplicate_groups),
        "identical_duplicate_excess_rows": identical_excess,
        "conflicting_duplicate_date_groups": conflicting_groups,
    }


def _summarize_symbol(
    symbol: str,
    raw_values: list[dict[str, Any]],
    meta: dict[str, Any],
    requested_start: str,
    requested_end: str | None,
    request_count: int,
    response_cap_hit: bool = False,
) -> dict[str, Any]:
    valid = _valid_ohlc_rows(raw_values)
    dates = sorted(str(row["datetime"])[:10] for row in valid)
    unique_dates = sorted(set(dates))
    duplicates = len(dates) - len(unique_dates)
    duplicate_diagnostics = _duplicate_ohlc_diagnostics(valid)
    first_date = unique_dates[0] if unique_dates else None
    latest_date = unique_dates[-1] if unique_dates else None
    age_days = None
    if latest_date:
        age_days = (datetime.now(timezone.utc).date() - date.fromisoformat(latest_date)).days
    currency = str(meta.get("currency", "")).strip().upper()
    currency_quote = str(meta.get("currency_quote", "")).strip().upper()
    crypto_quote_is_usd = symbol == BTC_SYMBOL and currency_quote in {
        "USD", "US DOLLAR", "US DOLLAR (USD)"
    }
    currency_pass = currency == "USD" or crypto_quote_is_usd
    return {
        "symbol": symbol,
        "requested_start": requested_start,
        "requested_end": requested_end,
        "request_count": request_count,
        "rows_returned": len(raw_values),
        "valid_ohlc_rows": len(valid),
        "invalid_rows": len(raw_values) - len(valid),
        "duplicate_dates": duplicates,
        **duplicate_diagnostics,
        "first_valid_date": first_date,
        "latest_bar_date": latest_date,
        "latest_bar_age_calendar_days": age_days,
        "exchange_timezone": meta.get("exchange_timezone"),
        "currency": "USD" if currency_pass else meta.get("currency"),
        "currency_metadata": meta.get("currency") or meta.get("currency_quote"),
        "currency_pass": currency_pass,
        "instrument_type": meta.get("type"),
        "response_cap_hit": response_cap_hit,
        "ohlc_adjustment": "split-adjusted; dividends excluded (adjust=splits)",
        "coverage_pass": bool(valid) and duplicates == 0 and currency_pass and not response_cap_hit,
    }


def _summarize_window(
    raw_values: list[dict[str, Any]],
    requested_start: str,
    requested_end: str | None,
) -> dict[str, Any]:
    valid = _valid_ohlc_rows(raw_values)
    dates = [str(row["datetime"])[:10] for row in valid]
    unique_dates = sorted(set(dates))
    duplicate_diagnostics = _duplicate_ohlc_diagnostics(valid)
    return {
        "requested_start": requested_start,
        "requested_end": requested_end,
        "rows_returned": len(raw_values),
        "valid_ohlc_rows": len(valid),
        "invalid_rows": len(raw_values) - len(valid),
        "duplicate_dates": len(dates) - len(unique_dates),
        **duplicate_diagnostics,
        "first_valid_date": unique_dates[0] if unique_dates else None,
        "latest_bar_date": unique_dates[-1] if unique_dates else None,
    }


def check_symbol(symbol: str, token: str, start_date: str = ETF_START_DATE) -> dict[str, Any]:
    raw_values: list[dict[str, Any]] = []
    meta: dict[str, Any] = {}
    requests_made = 0
    window_results: list[dict[str, Any]] = []
    try:
        windows = BTC_WINDOWS if symbol == BTC_SYMBOL else (
            ETF_WINDOWS if start_date == ETF_START_DATE else ((start_date, None),)
        )
        response_cap_hit = False
        for window_start, window_end in windows:
            payload = _get_json(_request_params(symbol, window_start, window_end), token)
            requests_made += 1
            values = payload.get("values")
            if not isinstance(values, list):
                raise ProviderRequestError("response has no values array")
            response_cap_hit = response_cap_hit or len(values) >= MAX_RECORDS_PER_REQUEST
            if not meta:
                candidate = payload.get("meta")
                meta = candidate if isinstance(candidate, dict) else {}
            window_results.append(_summarize_window(values, window_start, window_end))
            raw_values.extend(values)
        summary = _summarize_symbol(
            symbol,
            raw_values,
            meta,
            windows[0][0],
            windows[-1][1],
            requests_made,
            response_cap_hit,
        )
        summary["window_results"] = window_results
        return summary
    except ProviderRequestError as exc:
        return {
            "symbol": symbol,
            "request_count": requests_made,
            "history_status": "request_error",
            "error": str(exc),
            "coverage_pass": False,
        }
    except Exception as exc:
        return {
            "symbol": symbol,
            "request_count": requests_made,
            "history_status": "unexpected_error",
            "error": type(exc).__name__,
            "coverage_pass": False,
        }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate Twelve Data Basic daily history for the frozen cross-asset universe."
    )
    parser.add_argument("--start-date", default=ETF_START_DATE)
    parser.add_argument("--max-latest-age-days", type=int, default=5)
    args = parser.parse_args()

    try:
        datetime.strptime(args.start_date, "%Y-%m-%d")
    except ValueError:
        parser.error("--start-date must use YYYY-MM-DD.")
    if args.max_latest_age_days < 0:
        parser.error("--max-latest-age-days must be non-negative.")

    token = os.environ.get("TWELVE_DATA_API_KEY", "").strip()
    if not token:
        print("ERROR: set TWELVE_DATA_API_KEY in the environment; never pass it as a CLI argument.", file=sys.stderr)
        return 2

    results = [check_symbol(symbol, token, args.start_date) for symbol in ETF_SYMBOLS]
    results.append(check_symbol(BTC_SYMBOL, token, args.start_date))
    replacement_candidate_results = [
        check_symbol(symbol, token, args.start_date)
        for symbol in REPLACEMENT_CANDIDATES
    ]

    etf_dates = [row["first_valid_date"] for row in results[:-1] if row.get("first_valid_date")]
    common_etf_start = max(etf_dates) if len(etf_dates) == len(ETF_SYMBOLS) else None
    stale = [
        row["symbol"] for row in results
        if row.get("latest_bar_age_calendar_days") is None
        or row["latest_bar_age_calendar_days"] > args.max_latest_age_days
    ]
    all_coverage = len(results) == len(ETF_SYMBOLS) + 1 and all(row.get("coverage_pass") for row in results)
    common_window_pass = common_etf_start is not None and common_etf_start <= EXPECTED_ETF_COMMON_START
    summary = {
        "provider": "Twelve Data Basic",
        "checked_at_utc": datetime.now(timezone.utc).isoformat(),
        "plan_cost": "USD 0/month",
        "universe": {"etfs": list(ETF_SYMBOLS), "crypto_extension": BTC_SYMBOL},
        "requested_etf_start": args.start_date,
        "btc_windows": [{"start": start, "end": end} for start, end in BTC_WINDOWS],
        "etf_common_start": common_etf_start,
        "expected_etf_common_window_pass": common_window_pass,
        "expected_etf_common_start": EXPECTED_ETF_COMMON_START,
        "latest_data_stale_symbols": stale,
        "all_symbols_have_valid_history": all_coverage,
        "all_latest_bars_within_age_limit": not stale,
        "results": results,
        "replacement_candidate_results": replacement_candidate_results,
        "notes": [
            "Coverage metadata only; raw OHLC bars and API credentials are not printed or persisted.",
            "Daily OHLC is requested with adjust=splits: split-adjusted, dividend-unadjusted, suitable for range/ATR calculations subject to validation.",
            "Total-return/dividend-adjusted data is a separate series and is not requested by this probe.",
            "ETF and BTC histories are split into bounded windows to avoid silent 5,000-record truncation; any individual response at the cap fails closed.",
            "The Basic plan advertises 8 API credits/minute and 800/day; requests are paced at 8.5 seconds.",
            "Personal/internal non-display use only; do not publish raw provider data or expose it in a public app.",
            "IEMG is a parallel emerging-markets proxy sensitivity only; it does not affect the 19-ETF coverage gate.",
            "EEM is quarantined from the active panel because duplicate dates include conflicting OHLC; it is not repaired or deduplicated.",
            "A coverage pass does not validate cross-provider price accuracy, point-in-time universe survivorship, commercial licensing, or live execution quotes.",
        ],
    }
    print(json.dumps(summary, indent=2, default=str))
    return 0 if all_coverage and common_window_pass and not stale else 1


if __name__ == "__main__":
    raise SystemExit(main())
