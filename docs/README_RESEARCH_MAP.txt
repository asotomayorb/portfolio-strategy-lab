PORTFOLIO STRATEGY LAB — AUTHORITATIVE CURRENT STATUS (2026-12-10)
======================================================================

READ THIS SECTION FIRST. It supersedes stale status statements in the historical Phase 1/Phase 2 narrative below. The detailed historical protocols/results remain frozen and are not to be rewritten.

ACTIVE WORKSTREAM: RECON-20 R1 DATA ELIGIBILITY
- Frozen coverage register: 19 ETFs + BTC/USD. VWO replaces EEM; EEM is quarantined. BTC/USD is evaluated from its actual first observed date, not from the ETF 2007 start.
- RECON-20 R1 is an inventory, data-quality, licensing and independent-reconciliation gate only. No RECON-20 backtest is authorized.
- Tiingo Starter is EXCLUDED because persistent storage is not permitted; paid Tiingo tiers are excluded by the $0 rule. Twelve Data Basic remains a CONDITIONAL RESEARCH-ONLY CANDIDATE; exact ticker coverage, individual-use/retention rights and BTC/USD Basic entitlement (the symbol page labels BTC/USD as a trial symbol) require written clarification. Market History is a CONDITIONAL PARTIAL CANDIDATE for recent US ETF split-aware checks, but its crypto universe is Binance BTCUSDT (not BTC/USD) and exact daily ETF history must be verified. StashGamma is an ETF-only lead with unclear controlling licence/retention terms and no crypto. EEM remains quarantined due 604 conflicting duplicate-date groups. CoinAPI is excluded by the $0 rule. Coin Metrics Pro is NOT APPROVED for this AI-assisted workflow because its public Master Terms prohibit using its data in relation to any AI System. No provider is approved.
- Tiingo BTC preliminary endpoint checkpoint: run 48532756540 returned 5,556 valid/unique daily rows, 2011-08-19 through 2026-12-10, no duplicate groups and freshness pass. This does not prove calendar completeness, UTC bar boundary, exchange aggregation, OHLC correctness, independent reconciliation or licensing.
- UTC gap/history-quality validator is implemented and has 23 offline tests passed in run 48564303792. That push run skipped all live-data steps; it did not establish actual missing UTC dates.
- User-launched authenticated BTC-only workflow 48566248244 completed successfully. It returned 5,556 valid/unique dates, 5,593 expected calendar dates and 37 missing dates in 23 ranges; status is available_with_missing_utc_days and history_quality_pass=false. See section 21 of docs/RECON20_R1_PROVIDER_SCREEN_2026-12-09.txt.
- BTC gap diagnosis is still OPEN. Section 23 compares independent-source methodology; sections 25–26 record historical licensing/contract findings. CoinAPI is excluded by the permanent $0 constraint. Twelve Data Basic remains the conditional broad-panel candidate, subject to written retention/individual-use clarification, exact BTC/USD Basic entitlement and its known EEM data-quality failure. Market History may support ETF-only recent overlap checks but does not provide the frozen BTC/USD pair (documented Binance BTCUSDT only); StashGamma is ETF-only and its licence remains unverified. See docs/RECON20_R1_ZERO_COST_SOURCE_REASSESSMENT_2026-12-10.txt. No new provider API/catalogue was queried. Tiingo's actual constituent venues must be known before like-for-like reconciliation.
- Critical licensing update: Tiingo Terms last updated 2026-12-03 prohibit Starter/Trial persistent storage and explicitly prohibit using Tiingo Data to validate/reconcile/confirm another dataset. Power/Power Commercial permits internal predictive-model backtesting subject to derived-data restrictions; exact applicability to this repository and the proposed independent comparison is unresolved. Suspend all further Tiingo data operations until written clarification of the plan, retention, reconciliation direction and AI-tool conditions. See provider-screen section 24.

- User-approved checkpoint fixed 2026-12-10: preserve the Tiingo licensing block, BTC 37-date UTC gap failure, no-provider-approved state and prohibition on backtests/ingestion. The next step is written vendor clarification, not data retrieval. Current stage remains research-only: source eligibility, coverage and data-quality research; no strategy backtests or investment conclusions.
- Remaining gates: Twelve Data Basic written personal-research and persistent-retention clarification plus exact BTC/USD Basic entitlement; exact symbol coverage for all 19 ETFs + BTC/USD; split adjustment and BTC UTC/aggregation semantics; then bounded non-EEM metadata/quality diagnostic. Market History requires exact daily ETF coverage and a strict free-only quota check before any future use; it cannot replace BTC/USD. StashGamma requires controlling licence/retention review. Also complete ETF native calendars, corporate-action/split semantics and independent OHLC checks. Tiingo Starter and paid tiers, CoinAPI and all paid data plans remain excluded by cost/retention constraints.

CURRENT AUTHORITY / DOCUMENT ROUTING
1. Current universe and architecture: docs/MASTER20_RECONSTRUCTION_ARCHITECTURE_2026-12-09.txt.
2. Binding R1 rules and instrument register: docs/RECON20_R1_DATA_COVERAGE_PROTOCOL_2026-12-09.txt.
3. Current provider decisions and candidate status: docs/RECON20_R1_PROVIDER_SCREEN_2026-12-09.txt and docs/RECON20_R1_ZERO_COST_SOURCE_REASSESSMENT_2026-12-10.txt.
4. Current run/decision chronology: README.md, latest dated RECON-20 section.
5. Historical strategy research: Phase 1/1B/2 protocols and reports below; frozen legacy evidence only.

SUPERSEDED / EXPLICITLY EXCLUDED
- EEM: quarantined; do not use. VWO is the frozen replacement.
- Twelve Data Basic: conditional research-only candidate; no API pull until written rights/retention and exact BTC/USD entitlement clarification. Market History: conditional partial candidate for recent US ETF checks only; not a BTC/USD source. StashGamma: ETF-only lead, licence/retention unresolved. EEM is quarantined due 604 conflicting duplicate-date groups; do not deduplicate or select rows.
- TradingView: excluded from automated ingestion, backtesting and OHLC reconciliation.
- Yahoo Finance automated collection: not accepted as an ingestion/independent validation source absent explicit permission.
- Alpha Vantage free tier: not a full-history daily-OHLC solution; full history/adjusted daily endpoint require premium entitlement.
- OHLC.io Free: not a Master-20 source; insufficient symbol coverage/history.
- EODHD: not approved; earlier coverage/plan assessments are historical only.
- No backtests, data ingestion, provider purchase or strategy/universe changes until R1 gates are complete and separately authorized. Any provider requiring payment for the required universe/history is permanently excluded unless the user explicitly changes the 100%-free constraint.

HISTORICAL PHASE STATUS
Phase 1 and Phase 1B remain closed and frozen. Phase 2 historical work and extensions remain historical records; the 2026-12-07 audit found the Phase 2A engine does not implement the frozen S3 25% Dip + 25% ATR8 split when ATR8 is active, so affected S3 outputs and the full S1-S4 robustness conclusion remain provisional/blocked pending controlled integrity reruns. This does not authorize reopening definitions or mixing historical Phase results into RECON-20.

AUTOMATION SAFETY
- Generic CI runs unit tests only; it must not launch historical Phase 1/2 robustness/backtest scripts on every push.
- Historical Phase 1/2 research workflows are manual-dispatch only. A manual run requires separate explicit authorization and must not be triggered by documentation changes.
- Tiingo push runs are offline tests only; Tiingo Starter is excluded for persistent storage and paid tiers are excluded. Any future Twelve Data diagnostic must be separately authorized, bounded, metadata-only in logs, and never triggered by a push. Market History and StashGamma must not be queried until their candidate-specific coverage/licence gates clear; any future Market History key must have a strict free-only monthly cap and must never follow a 402/payment path.
- Twelve Data remains conditional for research only and must not perform authenticated queries on documentation pushes. EODHD is excluded as a complete source under the $0/history rule.
- Do not re-enable broad push triggers on frozen historical workflows.

DOCUMENT HYGIENE
Files prefixed/dated as provider or universe drafts may be retained as historical evidence. Their status banners identify whether they are superseded. Do not treat a retained historical document as an active instruction when this section or the binding R1 protocol says otherwise.

----------------------------------------------------------------------
HISTORICAL RESEARCH MAP CONTINUES BELOW
----------------------------------------------------------------------

PORTFOLIO STRATEGY LAB — RESEARCH MAP
========================================

START HERE
Read this map, docs/PHASE1_PROTOCOL.txt, docs/PHASE1B_PROTOCOL.txt and docs/PHASE2_PROTOCOL.txt before continuing. For Stage 2E execution also read docs/PHASE2E_PROTOCOL.txt.

HISTORICAL DECISION STATE — SNAPSHOT 2026-12-09; SUPERSEDED FOR CURRENT WORK BY THE R1 STATUS ABOVE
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

PHASE 2 HISTORICAL STATE — SNAPSHOT 2026-12-09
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


ZERO-COST PROVIDER FILTER — 2026-12-10
The user's hard constraint is 100% free on an ongoing basis: no subscription, temporary trial, paid credits, paid data-depth extension or essential paid feature. The screen in section 28 excludes all sources that fail this rule or cannot cover the full 19-ETF + BTC/USD panel with persistent storage and permitted use. No complete provider is currently approved. Do not reopen paid options merely because they offer a free trial, sample, or short history.


TWELVE DATA BASIC — CONDITIONAL RESEARCH-ONLY CANDIDATE — 2026-12-10
The user's current phase is research-only, not strategy backtesting. Twelve Data Basic is a genuine $0 plan (8 credits/minute, 800/day) and its current official materials list ETF market data and cryptocurrency market data in Basic. Public docs state that daily history for most symbols extends to the first trading date, with a 5,000-row maximum per request; US historical/EOD data is described as all-exchange aggregated and available on Basic. This makes it potentially useful for a bounded coverage/quality investigation, not yet a qualified dataset. Split-adjusted daily bars are documented, but Basic does not include the dividends/splits reference endpoints; total-return/dividend adjustment cannot be assumed. Legal terms permit internal processing/storage in principle but limit retention to the subscription's permitted duration and require deletion within 30 days after termination; exact persistent local retention under Basic remains unclear. The individual pricing page describes personal/internal use, while the agreement defines Internal Use as internal business purposes. Obtain written clarification for an individual doing private research and long-term local reproducibility before any data pull. EEM remains quarantined due to 604 conflicting duplicate-date groups in the prior diagnostic; never deduplicate or select one conflicting row. See provider-screen section 29. No API request or new data retrieval was made.
