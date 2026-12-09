PORTFOLIO STRATEGY LAB — RESEARCH MAP
========================================

START HERE
Read this map, docs/PHASE1_PROTOCOL.txt, docs/PHASE1B_PROTOCOL.txt and docs/PHASE2_PROTOCOL.txt before continuing. For Stage 2E execution also read docs/PHASE2E_PROTOCOL.txt.

CURRENT DECISION STATE
Phase 1 is COMPLETE.
Phase 1B fixed-ensemble extension is CLOSED.
No robust Phase 1 winner has been established.
No robust Phase 1B ensemble improvement has been established.
Value is omitted until comparable point-in-time historical valuation data are available.
Phase 2 is ACTIVE — Stages 2A, 2B, 2C and 2D are complete. Stage 2E robustness/generalization/uncertainty is frozen and pending execution.

PHASE 1B RESULT
Frozen combinations:
C1 = 50% B0 + 50% Momentum
C2 = 50% Momentum + 50% Dynamic Allocation
C3 = 1/3 B0 + 1/3 Momentum + 1/3 Dynamic Allocation

Development and walk-forward testing were completed. C2 was the closest candidate, but it did not consistently improve S5 Dynamic Allocation across common and expansive histories. C1 and C3 showed severe expansive-history drawdowns. Therefore no ensemble is promoted as a robust Phase 1 benchmark.

PHASE 1 FINAL STATE
Phase 1 core families: B0, B1, S1, S3, S4, S5, S6. Value omitted.
All Phase 1 robustness/generalization tests were completed.
Robust Phase 1 winner = NONE.

ANTI-REGRESSION RULE
Do not use Phase 2 concepts to modify historical Phase 1/1B definitions.
Freeze Phase 2 definitions before evaluating results.

PHASE 2 CURRENT STATE
Stage 2A contribution-only S1-S4 x D1-D3 is complete after the data-continuity correction.
Stage 2B froze D3 as the operational simultaneous-capital rule based on the pre-existing capital-priority design, not performance ranking.
Stage 2C deployment-speed research is complete; it remains a separate sensitivity dimension.
Stage 2D 0% versus 5% cash-floor sensitivity is complete; 5% remains the Phase 2E baseline.
Stage 2E protocol is frozen in docs/PHASE2E_PROTOCOL.txt.

PHASE 2E FROZEN ROBUSTNESS TESTS
A. Four chronological walk-forward/regime folds on common and expanding histories.
B. Leave-one-asset-out universe sensitivity on the current Phase 2 target universe.
C. Six pre-registered cost/slippage scenarios: 0/0, 10/0, 0/5, 10/5, 20/10, 30/20 bps.
D. External-universe generalization on the frozen 12-ETF Phase 1 external universe.
E. Newly reserved 10-ETF holdout: VUG, VTV, VEA, BND, LQD, SHY, DBC, XLF, XLK, VOO.
F. Circular moving-block bootstrap: 3/6/12 months, 6-month primary, 5,000 replicates, fixed seed 20260926, development universe only.

Core Phase 2E configuration: S1-S4, D3, 5% cash floor, zero initial capital, USD 1,000/month contribution, frozen daily/weekly ATR mechanics and baseline costs. Initial/extraordinary-capital deployment is not selected inside Stage 2E.

No Stage 2E result may alter definitions after inspection. No final Phase 2 strategy/rule set is selected until the complete 2A-2E evidence is synthesized.


PROSPECTIVE PHASE 2E EM-PROXY SENSITIVITY — 2026-12-09
EEM is quarantined due to conflicting duplicate OHLC and is replaced by VWO in the active 19-ETF data-coverage panel. IEMG is a parallel diagnostic proxy only. The frozen Phase 2E protocol and historical EEM-based result are not rewritten. See docs/PHASE2E_EM_PROXY_SENSITIVITY_PROTOCOL_2026-12-09.txt and scripts/run_phase2e_em_proxy_sensitivity.py. This prospective external-universe sensitivity uses VWO-only, IEMG-only, and dual-proxy variants while holding the total emerging-markets sleeve at 1/12 of invested allocation. It is pending independent OHLC/split reconciliation and licensing verification; no backtest is authorized yet.


MASTER-20 RECONSTRUCTION ARCHITECTURE — 2026-12-09
A new prospective architecture is approved and documented in docs/MASTER20_RECONSTRUCTION_ARCHITECTURE_2026-12-09.txt. It covers all 19 ETFs + BTC/USD through separate comparable-core, extended-universe and asset-class panels, while preserving historical Phase 1/1B/2 and Phase 2E definitions/results as legacy. It defines separate integrity reruns and new prospective research, BTC calendar controls, anti-leakage/holdout rules, data/licensing gates and reporting requirements. This architecture approval does not authorize backtests, provider approval, production snapshots, or changes to the Phase 2 user allocation. Current gates remain: pending offline validation, authenticated IEMG coverage, independent VWO/IEMG OHLC/split reconciliation and licensing review. Twelve Data remains NOT APPROVED.


RECON-20 R1 DATA COVERAGE PROTOCOL — 2026-12-09
The next prospective step is registered in docs/RECON20_R1_DATA_COVERAGE_PROTOCOL_2026-12-09.txt. R1 defines the exact 20-instrument register, per-source metadata schema, hard data/calendar/licensing gates, independent split-adjusted OHLC reconciliation, eligibility states and required artifacts. It is an inventory/integrity stage only, not a backtest. EEM remains quarantined; VWO provisional; IEMG diagnostic-only; other Master-20 assets are not yet assessed under R1. Twelve Data Basic remains NOT APPROVED. First review independent source methodology/licensing, then implement offline schema tests; no new market-data retrieval or backtest is authorized yet.


RECON-20 R1 PROVIDER SCREEN — 2026-12-09
Preliminary public-documentation screen is recorded in docs/RECON20_R1_PROVIDER_SCREEN_2026-12-09.txt. EODHD is the leading candidate for private validation on advertised history/coverage and explicit private backtesting permissions, but public derived outputs are not automatically permitted and require written clarification. OHLC.io has strong adjustment/metadata features, but Developer lacks crypto and has only five years; Pro includes crypto but has 15 years and internal-use rights, with public derived outputs requiring clarification. Massive/Polygon terms restrict publication absent written permission. Yahoo automation and Stooq licensing are not accepted at this stage. No provider or plan is approved; no subscription or data retrieval was initiated.
