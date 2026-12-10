import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import validate_tiingo_coverage as probe
from validate_tiingo_coverage import _crypto_price_record, _first_record, _positive, _valid_ohlc_rows, _valid_ohlc_date_bounds, _year_windows, _expected_daily_gaps, _btc_history_status, load_market_symbols


def test_first_record_handles_list_and_dict():
    assert _first_record([{"ticker": "QQQ"}]) == {"ticker": "QQQ"}
    assert _first_record({"ticker": "QQQ"}) == {"ticker": "QQQ"}
    assert _first_record([]) == {}


def test_positive_rejects_missing_or_invalid_prices():
    assert _positive(100.25)
    assert not _positive(None)
    assert not _positive("not-a-price")
    assert not _positive(0)


def test_timestamp_requires_iso_value_with_timezone():
    assert probe._valid_timestamp("2026-11-13T15:00:00Z")
    assert probe._valid_timestamp("2026-11-13T10:00:00-05:00")
    assert not probe._valid_timestamp(None)
    assert not probe._valid_timestamp("2026-11-13T10:00:00")
    assert not probe._valid_timestamp("not-a-timestamp")


def test_valid_ohlc_rows_accepts_daily_list_and_crypto_price_data():
    rows = [
        {"open": 10, "high": 12, "low": 9, "close": 11},
        {"open": 10, "high": 9, "low": 8, "close": 11},
        {"open": 0, "high": 12, "low": 9, "close": 11},
    ]
    assert _valid_ohlc_rows(rows) == 1
    assert _valid_ohlc_rows({"priceData": rows}) == 1
    assert _valid_ohlc_rows(rows[0]) == 1


def test_crypto_price_record_accepts_documented_object_and_list_variant():
    record = {"close": 65000, "date": "2026-11-09T15:00:00Z"}
    assert _crypto_price_record({"priceData": record}) == record
    assert _crypto_price_record({"priceData": [record]}) == record
    assert _crypto_price_record({"priceData": []}) == {}
    assert _crypto_price_record({}) == {}


def test_portfolio_symbols_are_loaded_from_allocation_file():
    equities, crypto_pair = load_market_symbols()
    assert equities == [
        "VT", "SMH", "INDA", "MSFT", "NVDA", "AVGO",
        "GLD", "URA", "XLE", "VHT", "PLTR", "QQQ",
    ]
    assert crypto_pair == "btcusd"


def test_new_equity_with_no_history_still_passes_current_price_coverage(monkeypatch):
    def fake_get_json(path, token):
        if "/intraday/" in path:
            return [{"ticker": "SPCX", "tngoLast": 42.5, "timestamp": "2026-11-09T15:00:00Z"}]
        return []

    monkeypatch.setattr(probe, "_get_json", fake_get_json)
    result = probe.check_equity("SPCX", "test-token", "2024-01-01", include_history=True)
    assert result["coverage_pass"] is True
    assert result["reference_price_available"] is True
    assert result["valid_daily_ohlc_rows"] == 0
    assert result["history_status"] == "no_history_in_requested_window"


def test_equity_without_current_reference_price_fails_coverage(monkeypatch):
    def fake_get_json(path, token):
        if "/intraday/" in path:
            return [{"ticker": "SPCX", "tngoLast": None}]
        return []

    monkeypatch.setattr(probe, "_get_json", fake_get_json)
    result = probe.check_equity("SPCX", "test-token", "2024-01-01")
    assert result["coverage_pass"] is False


def test_new_crypto_pair_with_current_price_does_not_require_history(monkeypatch):
    calls = {"count": 0}

    def fake_get_json(path, token):
        calls["count"] += 1
        if calls["count"] == 1:
            return [{
                "ticker": "btcusd",
                "baseCurrency": "btc",
                "quoteCurrency": "usd",
                "priceData": {"close": 65000, "date": "2026-11-09T15:00:00Z"},
            }]
        return [{"ticker": "btcusd", "priceData": []}]

    monkeypatch.setattr(probe, "_get_json", fake_get_json)
    result = probe.check_crypto("btcusd", "test-token", "2024-01-01", include_history=True)
    assert result["coverage_pass"] is True
    assert result["reference_price_field"] == "priceData.close"
    assert result["price_data_shape"] == "object"
    assert result["valid_daily_ohlc_rows"] == 0
    assert result["history_status"] == "no_history_in_requested_window"


def test_crypto_list_shaped_price_data_is_supported(monkeypatch):
    monkeypatch.setattr(
        probe,
        "_get_json",
        lambda path, token: [{
            "ticker": "btcusd",
            "baseCurrency": "btc",
            "quoteCurrency": "usd",
            "priceData": [{"close": 65000, "date": "2026-11-09T15:00:00Z"}],
        }],
    )
    result = probe.check_crypto("btcusd", "test-token", "2024-01-01")
    assert result["coverage_pass"] is True
    assert result["reference_price_field"] == "priceData.close"
    assert result["price_data_shape"] == "list"


def test_equity_uses_liquidity_reference_price_if_tngo_last_is_null(monkeypatch):
    monkeypatch.setattr(
        probe,
        "_get_json",
        lambda path, token: [{"ticker": "SPCX", "tngoLast": None, "lqRefPrice": 42.5, "timestamp": "2026-11-13T15:00:00Z"}],
    )
    result = probe.check_equity("SPCX", "test-token", "2024-01-01")
    assert result["coverage_pass"] is True
    assert result["reference_price_field"] == "lqRefPrice"


def test_history_is_not_requested_by_default(monkeypatch):
    requested = []

    def fake_get_json(path, token):
        requested.append(path)
        return [{"ticker": "SPCX", "tngoLast": 42.5, "timestamp": "2026-11-13T15:00:00Z"}]

    monkeypatch.setattr(probe, "_get_json", fake_get_json)
    result = probe.check_equity("SPCX", "test-token", "2024-01-01")
    assert result["coverage_pass"] is True
    assert len(requested) == 1
    assert "/intraday/" in requested[0]
    assert "history_status" not in result


def test_crypto_current_request_uses_documented_five_minute_interval(monkeypatch):
    requested = []

    def fake_get_json(path, token):
        requested.append(path)
        return [{
            "ticker": "btcusd",
            "baseCurrency": "btc",
            "quoteCurrency": "usd",
            "priceData": {"close": 65000, "date": "2026-11-13T15:00:00Z"},
        }]

    monkeypatch.setattr(probe, "_get_json", fake_get_json)
    result = probe.check_crypto("btcusd", "test-token", "2024-01-01")
    assert result["coverage_pass"] is True
    assert result["requested_resample_frequency"] == "5min"
    assert len(requested) == 1
    assert "tickers=btcusd" in requested[0]
    assert "resampleFreq=5min" in requested[0]


def test_equity_without_timestamp_fails_coverage_even_with_price(monkeypatch):
    monkeypatch.setattr(
        probe,
        "_get_json",
        lambda path, token: [{"ticker": "SPCX", "tngoLast": 42.5}],
    )
    result = probe.check_equity("SPCX", "test-token", "2024-01-01")
    assert result["reference_price_available"] is True
    assert result["timestamp_available"] is False
    assert result["coverage_pass"] is False


def test_crypto_without_timestamp_fails_coverage_even_with_price(monkeypatch):
    monkeypatch.setattr(
        probe,
        "_get_json",
        lambda path, token: [{
            "ticker": "btcusd",
            "baseCurrency": "btc",
            "quoteCurrency": "usd",
            "priceData": {"close": 65000},
        }],
    )
    result = probe.check_crypto("btcusd", "test-token", "2024-01-01")
    assert result["reference_price_available"] is True
    assert result["timestamp_available"] is False
    assert result["coverage_pass"] is False


def test_explicit_research_universe_overrides_portfolio_allocation(monkeypatch):
    import sys

    monkeypatch.setenv("TIINGO_API_KEY", "test-token")
    captured = []
    monkeypatch.setattr(probe, "check_equity", lambda symbol, *a, **k: captured.append(symbol) or {"coverage_pass": True})
    monkeypatch.setattr(probe, "check_crypto", lambda pair, *a, **k: captured.append(pair) or {"coverage_pass": True})
    monkeypatch.setattr(sys, "argv", ["probe", "--symbol", "SPY", "--symbol", "BTCUSD"])
    assert probe.main() == 0
    assert captured == ["SPY", "btcusd"]



def test_valid_ohlc_date_bounds_reports_earliest_and_latest_without_prices():
    rows = [
        {"date": "2008-01-02T00:00:00Z", "open": 10, "high": 12, "low": 9, "close": 11},
        {"date": "2007-12-31T00:00:00Z", "open": 10, "high": 12, "low": 9, "close": 11},
        {"date": "2007-12-30T00:00:00Z", "open": 0, "high": 12, "low": 9, "close": 11},
    ]
    assert _valid_ohlc_date_bounds(rows) == ("2007-12-31", "2008-01-02")



def test_year_windows_are_non_overlapping_and_cover_requested_dates():
    assert _year_windows("2019-11-01", "2021-02-03") == [
        ("2019-11-01", "2019-12-31"),
        ("2020-01-01", "2020-12-31"),
        ("2021-01-01", "2021-02-03"),
    ]


def test_crypto_history_uses_explicit_annual_windows_and_aggregates_dates(monkeypatch):
    requested = []

    def fake_get_json(path, token):
        requested.append(path)
        if "resampleFreq=5min" in path:
            return [{
                "ticker": "btcusd", "baseCurrency": "btc", "quoteCurrency": "usd",
                "priceData": {"close": 65000, "date": "2026-12-09T00:00:00Z"},
            }]
        if "startDate=2024-01-01" in path:
            bars = [{"date": "2024-01-01T00:00:00Z", "open": 10, "high": 12, "low": 9, "close": 11}]
        elif "startDate=2025-01-01" in path:
            bars = [{"date": "2025-01-01T00:00:00Z", "open": 11, "high": 13, "low": 10, "close": 12}]
        else:
            bars = [{"date": "2026-01-01T00:00:00Z", "open": 12, "high": 14, "low": 11, "close": 13}]
        return [{"ticker": "btcusd", "priceData": bars}]

    monkeypatch.setattr(probe, "_get_json", fake_get_json)
    monkeypatch.setattr(probe, "datetime", type("FixedDateTime", (probe.datetime,), {
        "now": classmethod(lambda cls, tz=None: cls(2026, 12, 9, tzinfo=tz))
    }))
    result = probe.check_crypto("btcusd", "test-token", "2024-01-01", include_history=True)

    history_requests = [path for path in requested if "resampleFreq=1day" in path]
    assert len(history_requests) == 3
    assert all("endDate=" in path for path in history_requests)
    assert result["valid_daily_ohlc_rows"] == 3
    assert result["unique_daily_dates"] == 3
    assert result["first_valid_daily_date"] == "2024-01-01"
    assert result["last_valid_daily_date"] == "2026-01-01"
    assert result["history_chunks_requested"] == 3
    assert result["history_freshness_pass"] is False


def test_get_json_retries_rate_limit_and_honors_retry_after(monkeypatch):
    from urllib.error import HTTPError
    from io import BytesIO

    calls = {"count": 0}
    sleeps = []
    class Headers(dict):
        pass

    def fake_urlopen(request, timeout=20):
        calls["count"] += 1
        if calls["count"] == 1:
            raise HTTPError(request.full_url, 429, "rate limited", Headers({"Retry-After": "3"}), BytesIO(b""))
        class Response:
            def __enter__(self):
                return self
            def __exit__(self, *args):
                return False
            def read(self):
                return b'{"ok": true}'
        return Response()

    monkeypatch.setattr(probe, "urlopen", fake_urlopen)
    monkeypatch.setattr(probe.time, "sleep", lambda seconds: sleeps.append(seconds))
    monkeypatch.setattr(probe.time, "monotonic", lambda: 100.0)
    monkeypatch.setattr(probe, "_LAST_REQUEST_MONOTONIC", None)
    assert probe._get_json("/test", "token") == {"ok": True}
    assert calls["count"] == 2
    assert sleeps == [12.0]



def test_expected_daily_gaps_reports_compact_ranges_and_complete_series():
    result = _expected_daily_gaps([
        "2024-01-01", "2024-01-02", "2024-01-05", "2024-01-08",
    ])
    assert result["expected_daily_dates"] == 8
    assert result["missing_daily_dates"] == 4
    assert result["missing_date_ranges"] == [
        {"start": "2024-01-03", "end": "2024-01-04"},
        {"start": "2024-01-06", "end": "2024-01-07"},
    ]
    assert result["daily_calendar_complete"] is False
    assert _expected_daily_gaps(["2024-01-01", "2024-01-02"])["daily_calendar_complete"] is True
    assert _expected_daily_gaps([])["daily_calendar_complete"] is False


def test_crypto_history_reports_expected_calendar_coverage(monkeypatch):
    requested = []

    def fake_get_json(path, token):
        requested.append(path)
        if "resampleFreq=5min" in path:
            return [{
                "ticker": "btcusd", "baseCurrency": "btc", "quoteCurrency": "usd",
                "priceData": {"close": 65000, "date": "2026-01-03T00:00:00Z"},
            }]
        bars = [
            {"date": "2024-01-01T00:00:00Z", "open": 10, "high": 12, "low": 9, "close": 11},
            {"date": "2024-01-03T00:00:00Z", "open": 11, "high": 13, "low": 10, "close": 12},
        ]
        return [{"ticker": "btcusd", "priceData": bars}]

    monkeypatch.setattr(probe, "_get_json", fake_get_json)
    monkeypatch.setattr(probe, "datetime", type("FixedDateTime", (probe.datetime,), {
        "now": classmethod(lambda cls, tz=None: cls(2024, 1, 3, tzinfo=tz))
    }))
    result = probe.check_crypto("btcusd", "test-token", "2024-01-01", include_history=True)
    assert result["valid_daily_ohlc_rows"] == 2
    assert result["unique_daily_dates"] == 2
    assert result["expected_daily_dates"] == 3
    assert result["missing_daily_dates"] == 1
    assert result["missing_date_ranges"] == [{"start": "2024-01-02", "end": "2024-01-02"}]
    assert result["daily_calendar_complete"] is False
    assert result["history_status"] == "available_with_missing_utc_days"


def test_btc_history_quality_requires_complete_unique_fresh_dates():
    complete = ["2024-01-01", "2024-01-02", "2024-01-03"]
    assert _btc_history_status(complete, 0, 0, True) == ("available", True)
    assert _btc_history_status(complete, 1, 0, True) == ("available_with_duplicate_dates", False)
    assert _btc_history_status(complete, 1, 1, True) == ("available_with_duplicate_dates", False)
    assert _btc_history_status(["2024-01-01", "2024-01-03"], 0, 0, True) == ("available_with_missing_utc_days", False)
    assert _btc_history_status(complete, 0, 0, False) == ("available_but_stale", False)
    assert _btc_history_status([], 0, 0, False) == ("no_history_in_requested_window", False)
