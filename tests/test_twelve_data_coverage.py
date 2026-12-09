import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import validate_twelve_data_coverage as probe


def _row(day="2026-12-08", open_=100, high=105, low=98, close=102):
    return {
        "datetime": day,
        "open": str(open_),
        "high": str(high),
        "low": str(low),
        "close": str(close),
        "volume": "1000",
    }


def test_frozen_universe_has_19_etfs_and_separate_btc():
    assert len(probe.ETF_SYMBOLS) == 19
    assert probe.ETF_SYMBOLS[0] == "SPY"
    assert probe.ETF_SYMBOLS[-1] == "BIL"
    assert probe.BTC_SYMBOL == "BTC/USD"


def test_request_uses_split_adjusted_daily_bars_and_no_dividend_adjustment():
    params = probe._request_params("SPY", "2007-12-01")
    assert params["interval"] == "1day"
    assert params["adjust"] == "splits"
    assert params["start_date"] == "2007-12-01"
    assert params["order"] == "ASC"
    assert "end_date" not in params


def test_etf_request_windows_are_split_under_5000_records():
    assert probe.ETF_WINDOWS == (
        ("2007-12-01", "2016-12-31"),
        ("2017-01-01", None),
    )


def test_btc_request_windows_are_split_under_5000_records():
    assert probe.BTC_WINDOWS == (
        ("2010-01-01", "2018-12-31"),
        ("2019-01-01", None),
    )
    assert all(start and (end is None or end > start) for start, end in probe.BTC_WINDOWS)


def test_valid_ohlc_rows_rejects_impossible_or_malformed_bars():
    rows = [
        _row(),
        _row(day="2026-12-07", high=97),
        {"datetime": "bad-date", "open": 1, "high": 2, "low": 1, "close": 2},
        {"datetime": "2026-12-06", "open": 0, "high": 2, "low": 1, "close": 2},
    ]
    assert probe._valid_ohlc_rows(rows) == [rows[0]]


def test_etf_check_requests_two_bounded_daily_windows(monkeypatch):
    requested = []

    def fake_get_json(params, token):
        requested.append((params, token))
        day = "2007-12-19" if "end_date" in params else "2026-12-08"
        return {
            "meta": {"exchange_timezone": "America/New_York", "currency": "USD", "type": "ETF"},
            "values": [_row(day)],
        }

    monkeypatch.setattr(probe, "_get_json", fake_get_json)
    result = probe.check_symbol("SPY", "private-token")
    assert result["coverage_pass"] is True
    assert result["request_count"] == 2
    assert result["first_valid_date"] == "2007-12-19"
    assert result["latest_bar_date"] == "2026-12-08"
    assert result["ohlc_adjustment"].startswith("split-adjusted")
    assert requested[0][0]["end_date"] == "2016-12-31"
    assert requested[1][0]["start_date"] == "2017-01-01"
    assert all(item[0]["symbol"] == "SPY" for item in requested)
    assert all(item[1] == "private-token" for item in requested)


def test_btc_check_merges_two_windows_and_detects_duplicate_dates(monkeypatch):
    requested = []

    def fake_get_json(params, token):
        requested.append(params)
        if len(requested) == 1:
            return {"meta": {"exchange_timezone": "UTC", "currency_quote": "US Dollar"}, "values": [_row("2010-07-18")]}
        return {"meta": {"exchange_timezone": "UTC", "currency_quote": "US Dollar"}, "values": [_row("2019-01-01"), _row("2026-12-08")]}

    monkeypatch.setattr(probe, "_get_json", fake_get_json)
    result = probe.check_symbol(probe.BTC_SYMBOL, "private-token")
    assert result["request_count"] == 2
    assert result["coverage_pass"] is True
    assert result["currency"] == "USD"
    assert result["first_valid_date"] == "2010-07-18"
    assert result["latest_bar_date"] == "2026-12-08"
    assert requested[0]["end_date"] == "2018-12-31"
    assert requested[1]["start_date"] == "2019-01-01"


def test_response_at_provider_cap_fails_closed(monkeypatch):
    monkeypatch.setattr(
        probe,
        "_get_json",
        lambda params, token: {
            "meta": {"currency": "USD"},
            "values": [_row("2026-12-08")] * probe.MAX_RECORDS_PER_REQUEST,
        },
    )
    result = probe.check_symbol("SPY", "private-token")
    assert result["response_cap_hit"] is True
    assert result["coverage_pass"] is False


def test_crypto_without_explicit_usd_quote_fails_currency_gate(monkeypatch):
    monkeypatch.setattr(
        probe,
        "_get_json",
        lambda params, token: {
            "meta": {"type": "Digital Currency"},
            "values": [_row("2026-12-08")],
        },
    )
    result = probe.check_symbol(probe.BTC_SYMBOL, "private-token")
    assert result["currency_pass"] is False
    assert result["coverage_pass"] is False


def test_duplicate_dates_fail_symbol_coverage(monkeypatch):
    monkeypatch.setattr(
        probe,
        "_get_json",
        lambda params, token: {
            "meta": {"currency": "USD"},
            "values": (
                [_row("2026-12-08"), _row("2026-12-08")]
                if "end_date" in params else []
            ),
        },
    )
    result = probe.check_symbol("SPY", "private-token")
    assert result["duplicate_dates"] == 1
    assert result["coverage_pass"] is False


def test_provider_error_is_sanitized_and_not_leaked(monkeypatch):
    def fail(params, token):
        raise probe.ProviderRequestError("HTTP 429")

    monkeypatch.setattr(probe, "_get_json", fail)
    result = probe.check_symbol("SPY", "very-secret-token")
    assert result["coverage_pass"] is False
    assert result["error"] == "HTTP 429"
    assert "very-secret-token" not in str(result)


def test_request_uses_authorization_header_and_never_puts_token_in_url(monkeypatch):
    from urllib.error import HTTPError

    captured = {}

    def fake_urlopen(request, timeout):
        captured["url"] = request.full_url
        captured["authorization"] = request.get_header("Authorization")
        raise HTTPError(request.full_url, 401, "Unauthorized", hdrs=None, fp=None)

    monkeypatch.setattr(probe, "urlopen", fake_urlopen)
    import pytest
    with pytest.raises(probe.ProviderRequestError, match="HTTP 401"):
        probe._get_json(probe._request_params("SPY", "2007-12-01"), "very-secret-token")
    assert "very-secret-token" not in captured["url"]
    assert captured["authorization"] == "apikey very-secret-token"


def test_main_reports_only_metadata_and_checks_common_start(monkeypatch, capsys):
    monkeypatch.setenv("TWELVE_DATA_API_KEY", "private-token")
    monkeypatch.setattr(sys, "argv", ["probe"])
    latest = date.today().isoformat()

    def fake_check(symbol, token, start_date):
        first = "2010-07-18" if symbol == probe.BTC_SYMBOL else "2007-12-19"
        return {
            "symbol": symbol,
            "first_valid_date": first,
            "latest_bar_date": latest,
            "latest_bar_age_calendar_days": 0,
            "coverage_pass": True,
        }

    monkeypatch.setattr(probe, "check_symbol", fake_check)
    assert probe.main() == 0
    output = capsys.readouterr().out
    assert '"expected_etf_common_window_pass": true' in output
    assert '"all_symbols_have_valid_history": true' in output
    assert "private-token" not in output


def test_missing_or_non_usd_currency_fails_symbol_coverage(monkeypatch):
    monkeypatch.setattr(
        probe,
        "_get_json",
        lambda params, token: {
            "meta": {"currency": "EUR"},
            "values": [_row("2008-01-02")] if "end_date" in params else [],
        },
    )
    result = probe.check_symbol("SPY", "private-token")
    assert result["valid_ohlc_rows"] == 1
    assert result["currency_pass"] is False
    assert result["coverage_pass"] is False



def test_replacement_candidate_is_diagnostic_not_part_of_frozen_universe():
    assert probe.REPLACEMENT_CANDIDATES == ("IEMG",)
    assert "VWO" in probe.ETF_SYMBOLS
    assert "EEM" not in probe.ETF_SYMBOLS
    assert "IEMG" not in probe.ETF_SYMBOLS
    assert len(probe.ETF_SYMBOLS) == 19


def test_main_reports_replacement_candidate_separately(monkeypatch, capsys):
    monkeypatch.setenv("TWELVE_DATA_API_KEY", "private-token")
    monkeypatch.setattr(sys, "argv", ["probe"])
    latest = date.today().isoformat()
    calls = []

    def fake_check(symbol, token, start_date):
        calls.append(symbol)
        first = "2010-07-18" if symbol == probe.BTC_SYMBOL else "2007-12-19"
        return {
            "symbol": symbol,
            "first_valid_date": first,
            "latest_bar_date": latest,
            "latest_bar_age_calendar_days": 0,
            "coverage_pass": True,
        }

    monkeypatch.setattr(probe, "check_symbol", fake_check)
    assert probe.main() == 0
    output = capsys.readouterr().out
    assert calls.count("IEMG") == 1
    assert '"replacement_candidate_results"' in output
    assert '"all_symbols_have_valid_history": true' in output
    assert "private-token" not in output


def test_window_diagnostics_isolate_duplicate_dates_by_request_window(monkeypatch):
    def fake_get_json(params, token):
        if "end_date" in params:
            values = [_row("2008-01-02"), _row("2008-01-02"), _row("2008-01-03")]
        else:
            values = [_row("2017-01-03"), _row("2026-12-08")]
        return {"meta": {"currency": "USD"}, "values": values}

    monkeypatch.setattr(probe, "_get_json", fake_get_json)
    result = probe.check_symbol("EEM", "private-token")
    assert result["duplicate_dates"] == 1
    assert [window["duplicate_dates"] for window in result["window_results"]] == [1, 0]
    assert result["window_results"][0]["requested_end"] == "2016-12-31"
    assert result["window_results"][1]["requested_start"] == "2017-01-01"


def test_common_window_accepts_first_trading_day_of_2008(monkeypatch, capsys):
    monkeypatch.setenv("TWELVE_DATA_API_KEY", "private-token")
    monkeypatch.setattr(sys, "argv", ["probe"])
    latest = date.today().isoformat()

    def fake_check(symbol, token, start_date):
        first = "2010-07-18" if symbol == probe.BTC_SYMBOL else "2008-01-02"
        return {
            "symbol": symbol,
            "first_valid_date": first,
            "latest_bar_date": latest,
            "latest_bar_age_calendar_days": 0,
            "coverage_pass": True,
        }

    monkeypatch.setattr(probe, "check_symbol", fake_check)
    assert probe.main() == 0
    output = capsys.readouterr().out
    assert '"etf_common_start": "2008-01-02"' in output
    assert '"expected_etf_common_window_pass": true' in output



def test_duplicate_ohlc_diagnostics_distinguish_identical_and_conflicting_rows():
    rows = [
        _row("2026-12-08", open_=100, high=105, low=98, close=102),
        _row("2026-12-08", open_=100, high=105, low=98, close=102),
        _row("2026-12-07", open_=100, high=105, low=98, close=102),
        _row("2026-12-07", open_=100, high=106, low=98, close=102),
        _row("2026-12-07", open_=100, high=105, low=98, close=102),
    ]
    result = probe._duplicate_ohlc_diagnostics(probe._valid_ohlc_rows(rows))
    assert result == {
        "duplicate_date_groups": 2,
        "identical_duplicate_excess_rows": 1,
        "conflicting_duplicate_date_groups": 1,
    }


def test_symbol_and_window_summaries_report_duplicate_identity_without_prices():
    rows = [
        _row("2026-12-08", open_=100, high=105, low=98, close=102),
        _row("2026-12-08", open_=100, high=105, low=98, close=102),
        _row("2026-12-07", open_=100, high=106, low=98, close=102),
        _row("2026-12-07", open_=100, high=105, low=98, close=102),
    ]
    window = probe._summarize_window(rows, "2026-12-01", "2026-12-31")
    symbol = probe._summarize_symbol(
        "EEM", rows, {"currency": "USD"}, "2026-12-01", "2026-12-31", 1
    )
    for result in (window, symbol):
        assert result["duplicate_dates"] == 2
        assert result["duplicate_date_groups"] == 2
        assert result["identical_duplicate_excess_rows"] == 1
        assert result["conflicting_duplicate_date_groups"] == 1
        assert not any(key in result for key in ("open", "high", "low", "close"))


def test_em_proxy_variants_preserve_equal_em_sleeve_weight():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
    import run_phase2e_em_proxy_sensitivity as sensitivity

    variants = sensitivity.build_variant_allocations()
    assert set(variants) == {"vwo_proxy", "iemg_proxy", "dual_proxy"}
    for name, (tickers, weights) in variants.items():
        assert abs(sum(weights.values()) - 0.95) < 1e-12
        assert len([ticker for ticker in tickers if ticker in sensitivity.BASE]) == 11
    assert abs(variants["vwo_proxy"][1]["VWO"] - 0.95 / 12) < 1e-12
    assert abs(variants["iemg_proxy"][1]["IEMG"] - 0.95 / 12) < 1e-12
    assert abs(variants["dual_proxy"][1]["VWO"] + variants["dual_proxy"][1]["IEMG"] - 0.95 / 12) < 1e-12
