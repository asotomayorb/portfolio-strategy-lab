"""Prospective Phase 2E external emerging-markets proxy sensitivity.

Does not modify or rerun the frozen Phase 2E protocol. Run only after
independent OHLC and licensing gates in the companion protocol are cleared.
"""
from __future__ import annotations

import shutil
import tempfile
from pathlib import Path

import pandas as pd

import run_phase2e as phase2e

BASE = ["SPY", "DIA", "IWM", "VGK", "TLT", "VNQ", "XLV", "XLP", "XLU", "XLI", "HYG"]


def build_variant_allocations():
    """Return tickers and weights; every variant has a 1/12 EM sleeve."""
    base_weight = 0.95 / 12
    return {
        "vwo_proxy": (BASE + ["VWO"], {**{t: base_weight for t in BASE}, "VWO": base_weight}),
        "iemg_proxy": (BASE + ["IEMG"], {**{t: base_weight for t in BASE}, "IEMG": base_weight}),
        "dual_proxy": (
            BASE + ["VWO", "IEMG"],
            {**{t: base_weight for t in BASE}, "VWO": base_weight / 2, "IEMG": base_weight / 2},
        ),
    }


def run_variant(name: str, tickers: list[str], weights: dict[str, float], outdir: Path):
    root = Path(tempfile.mkdtemp(prefix="phase2e_" + name + "_"))
    data_dir = root / "tickers"
    data_dir.mkdir()
    coverage = []
    try:
        for ticker in tickers:
            coverage.append(phase2e.fetch_yahoo(ticker, data_dir))
        allocation = root / "allocation.csv"
        pd.DataFrame({
            "Ticker": tickers,
            "Allocation %": [f"{weights[t] * 100:.10f}%" for t in tickers],
        }).to_csv(allocation, index=False)

        mod, generated = phase2e.load_engine("em_proxy_" + name, capture=False)
        mod.TICKER_DIR = data_dir
        mod.ALLOC = allocation
        result = phase2e.run_engine(mod, "expanding")
        result["validation_type"] = name
        result["universe"] = ",".join(tickers)
        cov = pd.DataFrame(coverage)
        cov["validation_type"] = name
        result.to_csv(outdir / f"{name}_results.csv", index=False)
        cov.to_csv(outdir / f"{name}_coverage.csv", index=False)
        generated.unlink(missing_ok=True)
    finally:
        shutil.rmtree(root, ignore_errors=True)


def main():
    outdir = phase2e.ROOT / "reports" / "phase2e_em_proxy_sensitivity"
    outdir.mkdir(parents=True, exist_ok=True)
    for name, (tickers, weights) in build_variant_allocations().items():
        run_variant(name, tickers, weights, outdir)
    print("Completed prospective EM proxy sensitivity; inspect three variant result and coverage files.")


if __name__ == "__main__":
    main()
