# Portfolio Strategy Lab

Reproducible research comparing investment strategy families before any user-specific strategy.

## CURRENT OPERATING STATUS — 2026-12-10

**Hard cost constraint added 2026-12-10:** all alternatives must be permanently 100% free. Paid subscriptions, paid history extensions, paid credits, trials and free samples that cannot meet the frozen panel are excluded. The current public-document screen still has no approved complete source for persistent, reproducible 19-ETF + BTC/USD history. CoinAPI is excluded because its API is metered/paid; EODHD Free, OHLC.io Free, Alpha Vantage Free, Tiingo Starter, Coin Metrics Community, Stooq and Nasdaq Data Link do not meet the complete requirement. Twelve Data Basic remains conditional pending licence/retention and exact BTC/USD Basic entitlement (its BTC/USD symbol page labels it a trial symbol). Market History is a conditional partial candidate for recent US ETF split-aware checks, but its documented crypto pair is Binance BTCUSDT, not BTC/USD; StashGamma is an ETF-only lead with unclear controlling data licence. See provider-screen section 28 and docs/RECON20_R1_ZERO_COST_SOURCE_REASSESSMENT_2026-12-10.txt. No provider is approved; no ingestion/reconciliation/backtest.

**Active workstream: RECON-20 R1 research only.** The frozen panel is 19 ETFs + BTC/USD; VWO replaces EEM. This phase is limited to provider eligibility, coverage, methodology and data-quality research; no strategy/backtest or investment-performance conclusions are authorized. Twelve Data Basic is reinstated as a conditional $0 research candidate, not approved for data retrieval until personal-use and persistent-retention rights are clarified. EEM remains quarantined. Tiingo Starter is excluded for persistent-storage restrictions; paid tiers are excluded.

- BTC-only authenticated Tiingo run [48566248244](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48566248244): 5,556 unique daily dates, 37 UTC-normalized date labels absent in 23 ranges, no duplicate groups, fresh; history_quality_pass=false. All reported gaps fall between 2011-08-24 and 2015-01-09; none were reported from 2015-01-10 onward. This concentration is diagnostic only, not proof of provider omission. Tiingo's official docs confirm exchange-selectable aggregate OHLCV and optional per-exchange `exchangeData`, but do not specify the default historical venue set or exact `1day` UTC boundary. See provider-screen sections 20–23.
- Critical licensing gate added: Tiingo Terms last updated 2026-12-03 prohibit persistent storage on Starter/Trial and explicitly prohibit using Tiingo Data to validate/reconcile/confirm another dataset. Power/Power Commercial backtesting rights are limited to qualifying internal predictive models and derived-product rules. Exact plan applicability and permission for the proposed cross-provider reconciliation are unresolved; all further Tiingo data operations are paused pending written clarification. See provider-screen section 24.
- **User-approved Checkpoint fixed 2026-12-10:** preserve the Tiingo contractual block, BTC history-quality failure (37 missing UTC-normalized dates), no-provider-approved state and prohibition on new ingestion/backtests. This checkpoint does not approve any provider or data use.
- Provider licence review extended: CoinAPI was previously the leading technical candidate, but is excluded by the user's hard 100%-free rule because its API is metered/paid; no paid plan or starter-credit path is eligible. Twelve Data Basic remains a conditional research-only candidate; individual-use eligibility, persistent retention and exact BTC/USD Basic entitlement need written clarification. Market History is a conditional partial candidate for recent US ETF split-aware checks, but does not provide the frozen BTC/USD pair; StashGamma is an ETF-only lead with licence/retention unresolved. See provider-screen section 29 and the zero-cost source reassessment. Coin Metrics Pro Master Terms permit customer-only storage but prohibit using its data in relation to any AI System; Community is a non-commercial subset whose exact BTC market candles/trades coverage is unverified. No alternate-provider API was queried. Details: provider-screen sections 25–26.
- Added [provider licensing clarification request template](docs/PROVIDER_LICENSING_QUESTIONS_2026-12-10.md) for Tiingo, CoinAPI and Coin Metrics. It is a draft only and has not been sent.
- Independent-source screen completed from official public documentation: Coin Metrics daily market candles use UTC day boundaries but forward-fill no-trade intervals (zero volume/trades), so trade-count/volume or raw trades—not row presence—must be checked. CoinAPI uses UTC and per-symbol OHLCV; its historical endpoint's nearest-bar behavior on the same UTC date needs validation before interpreting gaps. Neither source was queried or approved; Tiingo's effective-dated constituent venues must be known before like-for-like reconciliation. See provider-screen section 23.
- UTC history-quality validator and 23 offline tests are checkpointed; live BTC history remains quality-blocked. The workflow audit is complete: generic CI is unit-only, historical Phase 1/2 and EODHD workflows are manual-only, and provider push triggers run offline tests only. Validation runs [48573418165](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48573418165) and [48573500042](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48573500042) both completed successfully.
- Current binding documents: [research map](docs/README_RESEARCH_MAP.txt), [R1 data coverage protocol](docs/RECON20_R1_DATA_COVERAGE_PROTOCOL_2026-12-09.txt), [Master-20 architecture](docs/MASTER20_RECONSTRUCTION_ARCHITECTURE_2026-12-09.txt), and [provider screen](docs/RECON20_R1_PROVIDER_SCREEN_2026-12-09.txt).
- Phase 1/1B/2 reports below are historical evidence only. Do not run or modify them as part of RECON-20.

**Automation rule:** generic CI runs unit tests only. Legacy Phase 1/2 workflows are manual-dispatch only. Tiingo/Twelve Data push workflows run offline tests only; authenticated provider queries require a deliberate manual dispatch and separate authorization. Do not restore broad push triggers.

## START HERE
For current work, read docs/README_RESEARCH_MAP.txt and the binding RECON-20 R1 protocol/provider screen first. Read Phase 1/1B/2 protocols only when auditing their frozen historical research; they do not govern RECON-20.

## RECON-20 R1 — checkpoint fixed; provider contract review advanced — 2026-12-10

**User-approved Checkpoint:** the prior R1 state is now fixed as the current research boundary: Tiingo's contractual restriction is a hard gate; BTC's authenticated series still has 37 missing UTC-normalized calendar labels and fails historical quality; no provider is approved; no ingestion, reconciliation or backtest is authorized until data rights and methodology are resolved.

**Follow-on review:** CoinAPI is the leading technical candidate for venue-specific BTC/USD validation, but its binding Customer Agreement grants access for "internal business purposes only". Its public Usage Policy's examples of quantitative research/AI do not conclusively establish that an individual's personal portfolio research is covered. The reviewed agreement also does not clearly grant indefinite retention of downloaded market data or define all derived-output rights. Written provider confirmation is required before account creation, payment or data retrieval.

Coin Metrics' public Master Terms allow storage on a customer-restricted system under the applicable Order Form, but section 5.2(ix) prohibits using Coin Metrics services/data in relation to any AI System. It is therefore not eligible for this AI-assisted research workflow under the reviewed Pro terms. Community Data is a free non-commercial subset under a Creative Commons licence, but its coverage of the required BTC venue candles/trades and historical depth is not established.

A vendor clarification request template was created at `docs/PROVIDER_LICENSING_QUESTIONS_2026-12-10.md`. It has not been sent. No vendor was contacted; no account, payment method or API key was created; no API request, download, data transfer, code/dependency change or backtest was made. The provider screen and research map were updated in commits `3f15d5b1ca89036d8fc4dd3b96991a238a61b1bc` and `ed3af3c7a3ca91a930a9da0f37b78ca9859ae8dc`; the request template was created in commit `428eef135276949587a332dea462819c2d12d920`.

Files modified: `docs/RECON20_R1_PROVIDER_SCREEN_2026-12-09.txt`, `docs/README_RESEARCH_MAP.txt`, `docs/PROVIDER_LICENSING_QUESTIONS_2026-12-10.md`, and `README.md`.

**[PENDIENTE: obtain Twelve Data's written clarification of individual non-commercial research eligibility, Basic-tier persistent local retention, derived-output/metadata retention, exact 19 ETF + BTC/USD Basic coverage, split-adjustment rights and BTC/USD UTC/aggregation methodology. If cleared, run only a bounded non-EEM research/quality diagnostic. EEM remains quarantined due 604 conflicting duplicate-date groups. No provider approved; no strategy backtest or investment-performance analysis.]**

## Separate application workstream — 2026-11-11

The investment application is being simplified and separated from this research repository. Its frozen V1 scope is documented in [docs/INVESTMENT_PORTFOLIO_APP_V1_SPEC.md](docs/INVESTMENT_PORTFOLIO_APP_V1_SPEC.md). The first implementation slice is a private, local Streamlit portfolio monitor with demo data, editable holdings, local persistence and CSV import/export. It requires no API keys or broker connection. Market-data integration, indicators and read-only IBKR access are later gated stages. Order generation and execution are explicitly excluded until the user separately freezes operating rules.

This repository remains the research record for Phase 1/Phase 2 and provider evaluations. Application source code is intended for a separate GitHub repository; do not add application code or dependencies to the backtest/research engine.

## Historical Phase status snapshot — 2026-12-07 (superseded for current work)
Phase 1 is closed with no robust universal winner. Phase 1B is closed after development + walk-forward screening; later ensemble cost/external/holdout/bootstrap tests were not run. Phase 2 is PROVISIONAL / BLOCKED for S3 revalidation: the 2026-12-07 code audit found that the main Phase 2A engine does not implement the frozen S3 25% Dip + 25% ATR8 split when ATR8 is active. Phase 2D and 2E reuse that engine, so their S3 outputs and the full S1-S4 robustness conclusion are not valid until controlled reruns. See docs/PROJECT_AUDIT_CONTEXT_CONTINUITY_2026-12-07.txt. The current dataset review also found survivorship/selection limitations, a short common history, non-homogeneous expanding history and a 2026-09-11 vs 2026-09-24 coverage discrepancy. See docs/DATASET_BIAS_AND_S0_CASH_BENCHMARK_REVIEW_2026-12-07.txt. S0 (100% monthly DCA) and CASH-ONLY (0% nominal) are now defined as required Phase 2 benchmarks but have NOT been executed. Phase 3 remains blocked; Phase 1C remains proposed only.

Phase 1 compared Buy & Hold, DCA, Momentum, Rotation, Moving Average, Dynamic Allocation and Risk Parity. Value is intentionally omitted until comparable point-in-time historical valuation data are available; it is not treated as a failed strategy.

Phase 1 completed common/expansive histories, walk-forward, robustness and sensitivity tests, external-universe validation, reserved holdout and statistical uncertainty. No robust Phase 1 winner was established.

Phase 1B then tested three frozen fixed-weight ensembles:
- C1: 50% B0 + 50% Momentum
- C2: 50% Momentum + 50% Dynamic Allocation
- C3: 1/3 B0 + 1/3 Momentum + 1/3 Dynamic Allocation

C2 was the closest combination, but it did not consistently improve S5 Dynamic Allocation across common and expansive histories; C1 and C3 showed severe expansive-history drawdowns. No robust Phase 1B improvement was established.

Phase 1B was therefore closed after development plus walk-forward screening. Later ensemble cost/holdout/bootstrap tests were not used because no candidate survived the initial robustness gate.

Final Phase 1 synthesis: reports/PHASE1_FINAL_SYNTHESIS_2026-09-26.txt
Final Phase 1B synthesis: reports/PHASE1B_FINAL_SYNTHESIS_2026-09-26.txt

## Research rules
- Freeze definitions/config/data before evaluating results.
- Never optimize parameters or weights after seeing results.
- Robustness matters more than peak CAGR.
- Do not declare a winner from a single metric or period.
- Do not use Phase 2 concepts to alter Phase 1/1B.
- At the beginning of every step, reread the research map and applicable protocol.
- At the end of every step, update durable documentation.

## Repository
- tickers/ — historical CSV inputs.
- scripts/run_phase1.py — Phase 1 baseline.
- scripts/run_strategy_robustness.py — Phase 1 robustness.
- scripts/run_walkforward_robustness.py — Phase 1 walk-forward.
- scripts/run_phase1_sensitivity.py — Phase 1 parameter/universe sensitivity.
- scripts/run_phase1_external_universe.py — Phase 1 external-universe validation.
- scripts/run_phase1b.py — frozen Phase 1B ensemble screen.
- docs/ — durable protocols, status and results logs.
- reports/ — reproducible reports.

The ATR/pullback strategy belongs exclusively to Phase 2 and was not used in Phase 1 or Phase 1B.

## Phase 1 data-continuity audit — 2026-09-26
The Phase 2A missing-price issue does not apply to the frozen Phase 1 backtest engine. Phase 1 uses src/backtest.py, which maintains a mark_prices series and updates each asset only when a valid execution price exists; held positions continue to be marked at the latest valid price rather than being dropped from equity. Therefore the specific Phase 2A discontinuity found in run_phase2a.py could not have generated the Phase 1 results.

This audit does not reopen or alter Phase 1. It documents the engine-level distinction so Phase 2 corrections remain isolated from the closed Phase 1/1B results.

## Phase 2A checkpoint — 2026-09-26
Run 7 on commit 01fd4a06581fea55e0b815cc4fff826f48633c37 was rejected because held positions could disappear from daily equity when a daily close was unavailable.

Commit 42391fdfcae01c07d8c6f11d45b8bea80793e761 corrected that data-continuity issue by carrying forward the latest valid close and preserving pending orders when a valid execution open was temporarily unavailable. This was an engine/data-integrity correction, not a strategy or parameter change.

Run 8 completed successfully on the corrected engine and produced finite metrics plus the expected artifact. It tested all frozen S1-S4 strategies under D1/D2/D3 on common and expanding histories. Common-history CAGR was approximately 27.3%-28.5% with max drawdowns approximately -24.7% to -29.6%; expanding-history max drawdowns remained approximately -89.5% to -90.7%. These results are descriptive and do not establish a winner.

Stage 2A is therefore no longer blocked by the previously identified integrity issue, but Phase 2 remains open. Stage 2B rule reconciliation is complete with D3 frozen as the operational simultaneous-capital rule. Stage 2C deployment-speed research is frozen in docs/PHASE2C_PROTOCOL.txt and implemented in scripts/run_phase2c.py with workflow .github/workflows/phase2c.yml. The workflow has not started automatically from the connector-created workflow commit, so a manual GitHub Actions dispatch is currently required to execute Stage 2C. Cash-floor sensitivity, walk-forward, universe robustness, cost sensitivity, external holdout and statistical uncertainty remain pending.

## Phase 3 — preliminary
docs/PHASE3_PROTOCOL.txt defines the preliminary Phase 3 scope: integration of the strategy/rule set selected only after the Phase 1 + Phase 2 robustness gates into the investment platform, with two operating modes:
- Semi-automatic: generate proposed purchase orders and require explicit user confirmation before broker submission.
- Automatic: generate and submit orders after all frozen eligibility, allocation, duplicate-order, market-status, reconciliation and safety checks pass, with explicit enable/disable and emergency-stop controls.

Phase 3 is blocked until the research phases identify and freeze a strategy/rule set for integration. Phase 3 must not alter research logic retrospectively.

## Phase 2C failed-dispatch checkpoint — 2026-09-26
The first manual GitHub Actions dispatch of Stage 2C failed before research execution because scripts/run_phase2c.py contained literal \\n characters inside the result pd.concat expression, causing a Python syntax error. No Phase 2C results were produced or interpreted from that failed run.

Commit a88ba1b78532b0d5e26a970f69cae30753a09698 corrected only that syntax defect. The frozen Phase 2C protocol, deployment schedules, D3 rule, data and strategy definitions were not changed. The next action is to rerun the existing GitHub Actions workflow; no research definition needs to be revisited.


## Phase 2C second-failure checkpoint — 2026-09-26
The second manual dispatch (run 4, workflow run 36260808659) failed with the same syntax error because the prior correction accidentally wrote the two-character sequence \\n into the Python source rather than real line breaks. The GitHub job log confirms the failure at line 364 with SyntaxError: unexpected character after line continuation character; execution stopped before any Phase 2C calculations.

Commit ff0249456bc2038408bcd5baacdf23c0859a1852 now replaces that entire result-concatenation block with actual Python line breaks. The corrected file was re-read from GitHub and verified in the relevant block. No Phase 2C research definitions were changed.


## Phase 2C completion checkpoint — 2026-09-26
Stage 2C executed successfully in GitHub Actions run 5 (36260873980) after the line-ending correction in commit ff0249456bc2038408bcd5baacdf23c0859a1852. The artifact phase2c-deployment-speeds was extracted and validated. All six pre-registered deployment schedules were tested across S1-S4 with D3, 5% cash floor and common/expanding histories. Common-history results show a material deployment-speed effect, with scheduled 6-12 month deployment producing higher contribution-flow-adjusted return metrics than immediate deployment; 24 months moderates, and opportunities-only serves as the pre-registered no-forced-deployment control. No strategy or schedule is declared a winner. Stage 2C is now complete; Stage 2D cash-floor sensitivity is next. Research definitions remain frozen.


## Phase 2D first execution checkpoint — 2026-09-26
Phase 2D workflow run 1 (36263098087) reached the research script but failed before calculations because the temporary runpy copy of run_phase2a.py recomputed ROOT from its /tmp location, causing portfolio_allocation.csv to be searched under /tmp. No Phase 2D results were produced or interpreted from this run.

Commit eaa69b7a845e718f2c5cc9dd15d9a9bc8ee3a1a7 corrected only the Phase 2D wrapper so the patched temporary engine retains the repository ROOT. The frozen Phase 2A engine, Phase 2D protocol, strategy definitions, D3 rule, data and cash-floor comparison remain unchanged. The next push-triggered Phase 2D run must be validated before interpreting results.


## Phase 2D completion checkpoint — 2026-09-26
Stage 2D run 2 (workflow 36263161838) completed successfully after the wrapper root-path correction. The artifact phase2d-cash-floor was extracted and validated.

The frozen comparison tested 0% cash floor versus the validated 5% baseline using the same S1-S4 strategies, D3 deepest-first allocation, daily trigger evaluation, weekly HH52/Wilder ATR20W, USD 1,000/month recurring contributions, zero initial capital, costs and universe. The 0% run itself completed with finite metrics.

On the common 2020-09-30 to 2026-09-24 history, 0% cash-floor results were:
- S1: CAGR ~28.37%, max drawdown ~-29.27%, Sharpe ~1.068, cash utilization ~81.0%.
- S2: corrected rerun (D3) CAGR ~28.98%, max drawdown ~-25.57%, Sharpe ~1.128, cash utilization ~77.1%.
- S3: CAGR ~28.41%, max drawdown ~-29.26%, Sharpe ~1.069, cash utilization ~80.9%.
- S4: CAGR ~28.93%, max drawdown ~-25.69%, Sharpe ~1.127, cash utilization ~77.1%.

The corresponding expanding-history results remain subject to the previously observed extreme drawdowns (~-89.6% to -90.7%), so they are descriptive rather than evidence of robustness.

Phase 2D does not promote a strategy or alter the frozen baseline. Its role is to establish whether conclusions are materially sensitive to removing the 5% cash floor. Full interpretation requires direct comparison with the validated 5% baseline and then the remaining pre-registered robustness gates (walk-forward, universe, cost, external holdout and statistical uncertainty).


## Phase 2E protocol-freeze checkpoint — 2026-09-26
Stage 2E was frozen before execution in docs/PHASE2E_PROTOCOL.txt. The robustness set covers temporal folds, leave-one-asset-out universe sensitivity, six pre-registered friction scenarios, external-universe generalization, a newly reserved holdout, and circular moving-block bootstrap uncertainty. No Stage 2E result may change frozen definitions after inspection. Phase 3 remains blocked until the complete Phase 2 robustness gate is synthesized.


## Phase 2E execution checkpoint — 2026-09-26
The frozen Stage 2E suite is implemented in scripts/run_phase2e.py and .github/workflows/phase2e.yml. The implementation covers the pre-registered temporal, leave-one-asset-out, cost, external-generalization, newly reserved holdout and bootstrap tests without changing the frozen strategy definitions. The first workflow execution must be validated for engine integrity and artifact completeness before any Phase 2E results are interpreted.


## Phase 2E first execution — 2026-09-26
The installed Phase 2E workflow was triggered by the frozen script commit e530f374f4a6e689a569d6bfb526177ac9ae6f3f. Results remain uninterpreted until the GitHub Actions run and artifact are validated.


## Phase 2E first execution validation — 2026-09-26
The first frozen Stage 2E workflow (36266398095) completed successfully and uploaded all 10 expected artifact files. However, artifact validation found an integrity inconsistency: the external-generalization and reserved-holdout result rows report an end date of 2026-12-08 even though the frozen protocol cutoff is 2026-09-24 and the fetched Yahoo coverage files both end on 2026-09-24. The results are therefore **not interpreted** and Stage 2E is not marked complete.

This is treated as an execution/data-calendar integrity defect, not a strategy result. A guard has been added to scripts/run_phase2e.py so future runs fail rather than silently accepting a result calendar beyond the frozen cutoff or fetched coverage. The next step is to rerun the frozen suite, diagnose the underlying date propagation if the guard trips, and only then validate and synthesize the results. No Phase 2 definitions, parameters, candidates, weights or evaluation rules are changed.

## Phase 2E second execution checkpoint — 2026-09-26
The frozen Stage 2E rerun (workflow 36267441523) failed at the new integrity guard before artifact publication: the external-generalization result still reached 2026-12-08 while the protocol/download cutoff is 2026-09-24. The failure confirmed the guard is working, but the underlying calendar propagation defect required further isolation.

The diagnosis points to the shared OHLC date-normalization boundary as the next integrity point. The loader now parses ISO/YMD dates explicitly with ISO8601 while retaining day-first parsing for legacy exports, and Phase 2E now validates raw Yahoo coverage, parsed ticker coverage, and simulation result dates separately. A regression test was added for both ISO and legacy D/M/Y inputs. No strategy definitions, parameters, weights, data windows or candidate rules were changed.

The next action is to validate the new loader/diagnostic commit through GitHub Actions before interpreting any Stage 2E result.


## Phase 2E completion — 2026-09-26
The frozen Phase 2E robustness gate completed successfully in run 5 (commit dc74ce1381e59b7e1e3972fd781e7af14f6f0d35). Calendar integrity passed through the 2026-09-24 cutoff. Walk-forward, leave-one-asset-out universe sensitivity, six friction scenarios, external 12-ETF generalization, reserved 10-ETF holdout and 5,000-replicate circular moving-block bootstrap all completed.

The combined evidence does not establish a robust universal separation among S1-S4. S1 and S3 remain nearly indistinguishable; S2 and S4 show different return/drawdown/cash-utilization profiles rather than consistent dominance. No post-result parameter, strategy, allocation, cash-floor or deployment definition was changed.

Phase 3 remains blocked. Any further research is a separate extension and must not reopen the frozen Phase 2E definitions.

## Phase 2F — post-Phase-2 hybrid rebalancing sensitivity — 2026-09-27
Phase 2F is a separate sensitivity extension defined in docs/PHASE2F_REBALANCE_PROTOCOL.txt and implemented in scripts/run_phase2f_rebalance.py with workflow .github/workflows/phase2f_rebalance.yml.

All frozen S1-S4 candidates are tested because Phase 2E did not establish a robust winner. The comparison is contribution-only reweighting (future contributions correct current underweights, with no sales) versus contribution-first hybrid rebalancing with sale thresholds of 20% and 30% relative overweight. The monthly USD 1,000 contribution and 50% DCA / 50% dip-or-ATR8 structure are preserved; the DCA half is directed to current underweights first, while existing holdings are sold only beyond the registered threshold.

Phase 2F results passed artifact and baseline-control validation. Thresholds are sensitivity cases, not post-result optimization parameters.


## Phase 2G — first-year contributions then nine-year hold — 2026-09-27
Phase 2G is a separate post-Phase-2 deployment-pattern extension defined in docs/PHASE2G_FIRST_YEAR_ONLY_PROTOCOL.txt and implemented in scripts/run_phase2g_first_year_only.py with workflow .github/workflows/phase2g_first_year_only.yml.

The frozen S1-S4 definitions are reused without modification. Each historical cohort receives USD 1,000 on the first observed trading day of each of its first 12 calendar months (USD 12,000 total), followed by zero new contributions for the remainder of an approximately 10-year horizon. The validated run covered 18 cohorts.

Post-contribution CAGR medians across the 18 cohorts were approximately 60.25% (S1), 59.40% (S2), 60.24% (S3), and 59.40% (S4). Median final-equity multiples were 91.95x, 88.29x, 91.93x and 88.30x respectively. Median full-cohort max drawdowns were approximately -86.34%, -86.33%, -86.34% and -86.33%. The outcomes are highly dispersed and descriptive historical observations, not forecasts or expected returns; no Phase 2 winner is declared.

A separate lump-sum-at-day-one scenario is Phase 2H.
 
## Phase 2F execution results — 2026-09-27
The post-Phase-2 hybrid rebalancing sensitivity completed successfully in GitHub Actions run 36291833551. The artifact passed validation with 24 rows covering S1-S4, contribution-only/hybrid20/hybrid30 and common/expanding histories. Durable results are recorded in reports/PHASE2F_REBALANCE_2026-09-27.txt.

On the common 2020-09-30 to 2026-09-24 history, baseline CAGR was approximately 27.87%-28.13% with max drawdown -25.20% to -29.41%. Hybrid20 reduced CAGR to approximately 22.76%-23.67% while leaving max drawdown almost unchanged (-25.16% to -29.37%). Hybrid30 produced approximately 23.09%-24.16% CAGR with similarly little drawdown change (-25.16% to -29.37%). Sharpe was modestly higher in the hybrid cases, but cumulative rebalance turnover was substantial (~0.31-0.39 in the common history).

The expanding-history hybrid overlays materially reduced the previously observed ~-89% to -91% drawdowns to roughly -30% to -35%, but also reduced CAGR substantially. These are descriptive observations, not a basis for selecting a threshold. Phase 2F therefore provides no evidence that contribution-first hybrid rebalancing should replace the frozen Phase 2 baseline for the recurring-contribution case. It remains an implementation sensitivity where tighter weight control is preferred despite lower historical growth and additional sales.

## Phase 2H — lump sum / ten-year hold — 2026-09-27
Phase 2H is a separate post-Phase-2 sensitivity for a single initial USD 12,000 investment followed by zero contributions for approximately ten years. Because the frozen S1-S4 labels contain a 50% DCA sleeve, the registered lump-sum adaptation deploys that 50% sleeve immediately, target-weighted, while the remaining 50% follows the corresponding frozen dip/ATR8 opportunity logic. This adaptation is documented in docs/PHASE2H_LUMP_SUM_PROTOCOL.txt and implemented in scripts/run_phase2h_lump_sum.py with workflow .github/workflows/phase2h_lump_sum.yml.

The validated run covered 18 cohorts. Ten-year CAGR medians were approximately 68.17% (S1), 51.09% (S2), 68.17% (S3), and 67.50% (S4). Median final-equity multiples were 182.31x, 62.88x, 182.29x and 175.39x respectively. Median max drawdowns were approximately -87.57%, -85.44%, -87.54% and -87.66%. The results are highly cohort-dependent and descriptive historical observations, not forecasts or expected returns; no Phase 2 winner is declared.


## Phase 1 + Phase 2 synthesis — 2026-09-27 — SUPERSEDED FOR PHASE 2

The following Phase 2 synthesis was produced before the S2/S3 definition corrections and is retained only as historical comparison. It must not be used as the current Phase 2 conclusion.

## Phase 1 + Phase 2 synthesis — 2026-09-28 — COMPLETE

The corrected Phase 2 synthesis is complete after validation of corrected 2C/2E/2G/2H. The durable report is reports/PHASE2_FINAL_SYNTHESIS_2026-09-28.txt. The corrected robustness evidence does not establish a statistically robust universal winner among S1-S4.

## Historical pre-correction Phase 2 synthesis — 2026-09-27
The complete research set is now synthesized. Phase 1 does not produce a robust universal winner, and Phase 2E likewise does not establish a robust universal separation among S1-S4. Therefore the research does not justify declaring a single historically superior strategy from the frozen evidence.

For the user's stated decision priorities — (1) CAGR, (2) lower drawdown, (3) implementation simplicity — the evidence can be narrowed without pretending that the robustness gate selected a winner:
- Phase 1: S5 Dynamic Allocation provides the lowest common-history drawdown among the main families (about -21.2%) but lower common-history CAGR (about 22.3%). Momentum/Rotation and Buy & Hold have higher historical CAGR in some development histories but materially different drawdown/generalization behavior. No Phase 1 family is promoted as the universal choice.
- Phase 2 common-history baseline: S4 has the highest CAGR among S1-S4 (about 28.13%) and S2 has the lowest max drawdown (about -25.20%); S1 and S3 are effectively indistinguishable. These differences are small relative to the robustness uncertainty and must not be treated as a winner declaration.
- Phase 2F shows that adding sales to the contribution-only reweighting baseline reduced common-history CAGR substantially while leaving drawdown almost unchanged; it is therefore an implementation sensitivity rather than an improvement to the no-sale baseline.
- Phase 2G/2H show that the recurring-contribution CAGR cannot be reused for one-year-only contributions or a lump sum. Those extensions are scenario sensitivities, not candidate-selection tests.
- Phase 3 remains blocked until a human decision explicitly accepts the non-separating robustness evidence and freezes the operating rule set.

Practical research shortlist for the next decision step: retain S2 and S4 as the two materially distinct Phase 2 profiles (lower-drawdown profile versus higher-CAGR profile), while treating S1/S3 as near-duplicates for decision purposes. This is a descriptive shortlist, not a statistical or historical winner selection.


## Phase 2I — operational comparison — 2026-09-27 — SUPERSEDED FOR PHASE 2

The following operational comparison used the pre-correction S2 definition and is retained only for historical comparison. It must not be used for the corrected S2/S3 decision.

## Historical Phase 2I — operational comparison — 2026-09-27
The completed research is now reduced to an operational comparison of S2 and S4 without reopening the frozen Phase 2E robustness gate. Durable details are recorded in docs/PHASE2I_OPERATIONAL_COMPARISON_2026-09-27.txt.

For the recurring-contribution implementation, the validated baseline is contribution-only reweighting: future DCA contributions correct current underweights first, with no existing-position sales. Phase 2F found that adding sales materially reduced common-history CAGR while changing drawdown very little.

The two retained profiles are:
- S2: corrected rule as above; prior common-history metrics are superseded pending the corrected full Phase 2 rerun.
- S4: 100% ATR8 when active, otherwise S1; common-history CAGR 28.13%, max drawdown -27.85%, Sharpe 1.091.

S2 therefore has the lower observed drawdown and simpler state structure; S4 has the slightly higher observed CAGR and a more conditional rule. These are descriptive differences, not a robust statistical winner. Phase 2G/2H remain separate capital-deployment sensitivities.

Phase 3 remains blocked until the human freezes the operating rule set.


## S2/S3 definition correction and full Phase 2 revalidation — 2026-09-28
Definition errors were found in the original Phase 2 implementation: S2 was treated as ATR8-only when no ATR8 opportunity was active, and S3 did not fall back to S1 when no ATR8 opportunity was active. The intended frozen behavior is conditional: S2 = 50% DCA + 50% ATR8 when ATR8 is active, otherwise S1; S3 = 50% DCA + 25% Dip + 25% ATR8 when ATR8 is active, otherwise S1.

The repository protocols, Phase 2 engine and affected post-Phase-2 extensions were corrected. All corrected Phase 2A/2C/2D/2E/2F/2G/2H reruns completed successfully and were validated. The corrected common recurring-contribution baseline is approximately 27.87%-28.47% CAGR with -29.22% to -25.52% max drawdown across S1-S4. Phase 2E bootstrap pairwise probabilities remain near 50%, so the robustness gate does not establish statistically robust separation. Phase 2G and 2H confirm that recurring-contribution CAGR cannot be reused for first-year-only or lump-sum capital deployment. The earlier Phase 2 synthesis and S2/S4 operational comparison remain historical and superseded for decision purposes.


## External market-data provider evaluation — 2026-11-09
The live-data architecture is being evaluated separately from broker connectivity: an external Market Data Provider supplies historical OHLC and reference prices; the broker adapter (initially IBKR) supplies account state and independently validates executable quotes and order conditions. TradingView is not a data dependency. The current portfolio scope is 12 US-listed securities/ETFs plus BTCUSD. Tiingo is the first technical proof-of-concept candidate because its documented 24x5 consolidated US equity reference-price feed and crypto API may cover both groups, and its individual Starter plan is listed as free. This is not a production approval: symbol-by-symbol entitlement checks, BTCUSD checks, data-quality/latency tests, history/adjustment validation and comparison against IBKR remain mandatory. No provider key is stored in the repository. See docs/MARKET_DATA_PROVIDER_EVALUATION_2026-11-09.txt. Phase 3 remains blocked until the user explicitly freezes operating rules and all safety gates pass; this evaluation does not select a Phase 2 strategy or enable order generation/execution.

Provider caveat: Tiingo's Crypto Top-of-Book endpoint is documented as deprecated due to unreliable cross-exchange bid/ask construction. The proof of concept must use its Crypto Prices endpoint for BTC reference/last-price and OHLC data only; executable BTC pricing must be independently validated by IBKR. BTC order proposals stay disabled if IBKR cannot supply a suitable executable quote. See the provider evaluation document for the complete gate list.

A read-only REST coverage probe is now available at scripts/validate_tiingo_coverage.py, with helper tests in tests/test_tiingo_coverage.py. It checks current reference-price coverage for portfolio symbols; available daily OHLC history is informational and does not impose a minimum listing age or history length. Live validation remains pending until TIINGO_API_KEY is configured outside the repository. It does not connect to the strategy/order path or authorize trades.

A manual GitHub Actions workflow, `.github/workflows/tiingo-coverage.yml`, can run the REST probe after the user adds a repository Actions secret named `TIINGO_API_KEY`. The token is not committed or passed as a workflow input. See the provider evaluation document for setup and limitations.


## Market-data age and history requirement — 2026-11-09
The production market-data provider must supply current reference prices for eligible instruments regardless of listing age; there is no 52-week minimum age/history requirement. Newly listed instruments (for example, SPCX) must be displayed with only the history actually available. Historical OHLC is optional for production display and remains primarily part of the experimental/backtest research dataset. HH52 must remain unavailable until 52 weeks of valid observations exist; ATR20W must remain unavailable until 20 valid weekly observations exist. Any combined ATR%-to-HH52 signal remains unavailable until both inputs are valid. Do not fabricate, backfill, or extrapolate missing history. The Tiingo coverage probe now gates symbol coverage on current reference-price availability and treats historical row counts as informational only.


## Market-data provider decision — 2026-11-10
Tiingo is a **conditional fit**, not yet approved: it is a strong low-cost candidate for current reference prices on the present 12 US-listed equities/ETFs plus BTCUSD, but it has not yet passed authenticated symbol coverage or WebSocket continuity/latency tests. Its 24x5 consolidated US-equity reference feed is included on Starter; this is not an executable NBBO guarantee. Crypto Prices may be used for BTCUSD reference/last only; the deprecated cross-exchange Crypto Top-of-Book must not be used. Starter's published quotas appear ample in principle for 13 instruments; Power at USD 30/month is not justified until measured usage proves otherwise. Both individual tiers are internal-use-only.

Tiingo should not be called a provider for "almost any asset" in real time: global catalog/EOD coverage does not establish real-time quotes for all global venues or asset classes. Twelve Data has broader published global asset-class coverage but Grow is USD 79/month and its US real-time stock feed represents about 5% of US volume. Massive has broad US stocks/indices/currencies/futures coverage, but real-time stocks require a materially more expensive tier. A vendor-neutral, multi-provider architecture is preferable if the universe expands.

The REST coverage probe now checks current reference prices by default (13 current portfolio instruments) and does not request historical data unless explicitly invoked with --include-history. A live verdict still requires a user-owned TIINGO_API_KEY configured as an Actions secret or local environment variable, plus WebSocket soak testing and IBKR price comparison. Do not paste the token into chat or commit it.


## EODHD daily-data evaluation — 2026-11-11
EODHD is a strong candidate for daily historical OHLC/close data, while IBKR remains responsible for intraday quotes, account state and executable-order validation. This is a separate data-provider evaluation; it does not modify Phase 1/Phase 2 research or unblock Phase 3. See docs/EODHD_PROVIDER_EVALUATION_2026-11-11.txt.

The portfolio's current 12 US-listed instruments are mapped to SYMBOL.US and BTCUSD to BTC-USD.CC. An offline-tested, read-only coverage probe is available at scripts/validate_eodhd_coverage.py with tests/test_eodhd_coverage.py and manual workflow .github/workflows/eodhd-coverage.yml. It checks daily OHLC availability and reports actual date coverage; a new listing passes basic coverage with any valid bar and is not required to have 52 weeks of history. Live validation remains pending until the user configures EODHD_API_KEY as a GitHub Actions secret or local environment variable.

Important adjustment caveat: EODHD's EOD endpoint returns raw OHLC, while adjusted_close reflects both splits and dividends. ATR20W and weekly swing highs must not be calculated from adjusted_close. Split-adjusted OHLC requires the Technical API or a separately validated corporate-action adjustment. Data corrections can revise historical records and adjusted_close; persist dated snapshots for reproducible analysis.

Personal EODHD plans do not permit business use, multi-user access or displaying/distributing data through an app/product. A commercial licence must be arranged before making the product available to others, even before revenue is earned. EODHD has not been approved for production and no provider key is stored in the repository.

### EODHD split-adjusted OHLC validation — 2026-11-12
The successful authenticated EOD coverage run confirms 13/13 instruments return valid daily OHLC, but the EOD endpoint's OHLC is raw and cannot be used directly across historical stock splits. Official EODHD methodology identifies Technical API `function=splitadjusted` as the split-only OHLC source (no dividend adjustment); each Technical API request consumes five API calls and the endpoint is listed under EOD+Intraday — All World Extended / All-In-One.

A separate workflow is available at `.github/workflows/eodhd-split-adjustment.yml`. The first Technical API probe returned HTTP 403 for NVDA and QQQ, while the EODHD Corporate Actions splits endpoint succeeded. The probe now reconstructs split-adjusted OHLC from raw EOD bars and the splits endpoint, with offline tests for forward, reverse and multiple split ratios. It reuses the existing `EODHD_API_KEY` secret and does not modify strategy logic. The live response confirmed NVDA's 10-for-1 split on 2024-06-10, but the subscribed EOD history returned only 251 bars from 2025-11-12 onward, so no pre-split bars were available to exercise the adjustment against live history. Full historical validation requires a plan with more than one year of EOD history.

This two-symbol probe is not a complete portfolio-wide validation. A successful result still requires broader symbol testing, data-quality checks and a separately approved commercial licence before app/product use. EODHD personal plans do not authorize multi-user or commercial app distribution. See `docs/EODHD_PROVIDER_EVALUATION_2026-11-11.txt`.


EODHD subscription checkpoint (2026-11-12): the authenticated EOD requests returned 251 daily bars per instrument, beginning 2025-11-12, despite a 2023-01-01 request. This matches the Free plan's one-year history limit. The splits endpoint did return NVDA's 2024-06-10 10-for-1 event. The algorithm is covered by offline tests, but live pre/post-split OHLC comparison remains unverified until historical EOD coverage includes bars before that event. The paid EOD Historical Data — All World plan is the lower-tier published package that includes full EOD history and corporate actions; Technical API is not required for the corporate-action adjustment method. Do not upgrade until the user approves the cost and the exact intended licence/use case is settled.


## Tiingo authenticated coverage checkpoint — 2026-11-13

GitHub Actions run [43458093869](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/43458093869) confirmed the `TIINGO_API_KEY` secret is configured. All 12 US-listed equity/ETF instruments returned a valid `tngoLast` reference price and timestamp. BTCUSD metadata resolved correctly (`btcusd`, base `btc`, quote `usd`), but the response contained no usable `priceData.close` or timestamp; total coverage was 12/13. This isolates the failure to the Crypto Prices payload/field response rather than general authentication. The probe now emits sanitized response-shape diagnostics and accepts object- or list-shaped `priceData`. Tiingo remains conditional and not approved until BTCUSD reference pricing passes. Do not use the deprecated Crypto Top-of-Book endpoint or weaken the coverage gate. See `docs/MARKET_DATA_PROVIDER_EVALUATION_2026-11-09.txt`.


## Tiingo crypto interval diagnostic — 2026-11-13
The BTCUSD REST probe now explicitly requests the documented `5min` Crypto Prices resampling interval. The previous authenticated run (43458093869) passed 12/13 instruments; BTCUSD metadata resolved but no usable `priceData.close`/timestamp was returned. This change tests whether relying on the endpoint's implicit interval caused the missing latest bar. The positive-price and timestamp gate remains unchanged; BTC is still uncovered and Tiingo remains conditional until the next authenticated Actions run confirms otherwise. The probe remains read-only and does not authorize trading.


## Tiingo coverage timestamp gate — 2026-11-13
The coverage probe now requires a positive reference price **and** a parseable timezone-aware ISO timestamp for each instrument. Earlier diagnostics recorded timestamps but did not include them in the pass/fail boolean. Unit tests now cover missing/malformed timestamps for equities and BTCUSD. The 5-minute BTCUSD request remains an authenticated diagnostic; no provider approval is implied until Actions confirms all 13 instruments.

## External passive-global strategy proposal review — 2026-12-07

The Gemini proposal has been reviewed and recorded in `docs/STRATEGY_PROPOSAL_REVIEW_2026-12-07.txt`. Its broad passive-global direction is retained as a credible candidate, but no live portfolio migration or liquidation is authorized. The tax-loss-harvesting and dividend-withholding claims require instrument-level Chilean tax review; the US-Chile treaty generally provides a 15% US dividend withholding rate for eligible residents with valid documentation, rather than an assumed blanket 30%. VWRA is an Ireland-domiciled accumulating FTSE All-World fund covering developed/emerging large and mid caps (not the full small-cap market); IB01 is short US Treasury 0-1 year exposure and is not identical to SGOV. WSML is global developed small-cap, not a small-cap-value ETF. The user-provided holdings snapshot also differs from the repository's frozen `portfolio_allocation.csv`.

Recommendation: retain completed Phase 1/1B and corrected Phase 2 results unchanged. A separately versioned Phase 1C passive-global benchmark extension (100/0, 90/10, 85/15 and 80/20 global equity / short Treasury scenarios) is proposed for pre-registration, not yet approved or executed. Reconcile actual IBKR positions/tax lots and obtain Chilean tax review before any liquidation or UCITS migration. No Phase 3 or live-order gate is changed.



## Project continuity and implementation audit — 2026-12-07

The user approved a checkpoint of the Gemini proposal review. This is a review checkpoint only: it does not approve a portfolio migration, authorize orders, or freeze Phase 1C.

A static repository audit found a material Phase 2 implementation mismatch: the main engine `scripts/run_phase2a.py` routes S3 through the S1-style 50% opportunity allocation even when ATR8 is active, instead of splitting the opportunity budget into 25% Dip + 25% ATR8. `scripts/run_phase2d.py` and `scripts/run_phase2e.py` reuse that engine, so their S3 outputs are not valid evidence for the frozen S3 definition. The Phase 2E S3-vs-S1 comparison is especially compromised because those paths make the two strategies effectively identical. Separate S3 branches in 2C/2F/2G/2H contain the intended split, but source inspection alone does not validate their historical run artifacts.

The research map, Phase 2 protocol status header and Phase 2I operational comparison also contain stale status text. Do not use those status labels to resume execution without reconciling them against this audit.

Full findings and a controlled corrective sequence are recorded in `docs/PROJECT_AUDIT_CONTEXT_CONTINUITY_2026-12-07.txt`. No strategy code or historical result was changed by the audit. Phase 1 and Phase 1B remain closed; Phase 2 is provisional/blocked for S3 revalidation; Phase 3 remains blocked; Phase 1C is proposed only and has not started.


## Approved checkpoints and data/universe audit — 2026-12-07

The user approved a checkpoint of the 2026-12-07 project continuity audit. This checkpoint records the audit state; it does not approve live trading, a portfolio migration, or Phase 1C.

The follow-up dataset audit concludes that the 13-instrument current portfolio dataset is suitable for exploratory analysis of this specific portfolio, but insufficient to establish general long-horizon strategy robustness. The common history is approximately six years and begins with PLTR on 2020-09-30; the 319-month expanding history has changing asset composition. The universe is selected from current holdings and omits delisted/failed instruments, so it does not correct survivorship/selection bias. ETF external and reserved holdouts are generalization samples, not point-in-time survivorship-free universes. Current CSV coverage is also inconsistent: 11/13 assets end 2026-09-11 while BTC and INDA end 2026-09-24, despite reports/protocols using 2026-09-24 as the endpoint. The exact data snapshot used by historical workflows must be reconciled.

Additional benchmark definitions are registered for the next controlled Phase 2 comparison:
- S0 — 100% monthly DCA into the frozen target allocation, no Dip/ATR timing.
- CASH-ONLY — same monthly contributions held as cash at 0% nominal return, no asset purchases.

Neither benchmark has been backtested yet. Do not substitute Phase 1 B1 results for Phase 2 S0; their capital-flow mechanics differ. Run S0, CASH-ONLY and corrected S1-S4 on the same data snapshot, contribution dates, costs, execution and cash-floor assumptions. S3 revalidation remains a prerequisite. Full analysis and protocol are in `docs/DATASET_BIAS_AND_S0_CASH_BENCHMARK_REVIEW_2026-12-07.txt`.

## Cross-asset research universe freeze and provider gate — 2026-12-09
The user explicitly approved freezing the 19-ETF cross-asset research universe and a separate BTCUSD extension on 2026-12-09. The frozen list and design are documented in `docs/RESEARCH_UNIVERSE_PROPOSAL_2026-12-09.txt`. This freezes only the research instruments; it does not approve a market-data provider, subscription purchase, portfolio migration, strategy selection or live trading. The existing 13-instrument portfolio remains a separate case study.

Authenticated provider checks are recorded in `docs/CROSS_ASSET_UNIVERSE_PROVIDER_COVERAGE_2026-12-09.txt`:
- EODHD: 20/20 symbols returned valid daily bars with no duplicate dates, but actual history was only approximately one year (ETF 2025-12-09 to 2026-12-08; BTC through 2026-12-09) despite a 2007-12-01 request. The current plan therefore fails the study's historical-depth requirement. Raw OHLC is not split-adjusted; adjusted_close includes dividends and splits.
- Tiingo: the initial run passed 11/20 current reference-price checks before the remaining calls were rate-limited. A later run returned HTTP 429 for all 20 after the hourly quota had been exhausted. This is INCONCLUSIVE, not a symbol-coverage rejection. The workflow now requires manual dispatch for authenticated calls; offline unit tests pass. Historical-depth entitlement, WebSocket continuity and IBKR price comparison remain untested.

No provider is approved and no subscription upgrade is authorized. No research data snapshot was acquired and no backtests were run. Do not begin the cross-asset study until full historical coverage, split-adjusted OHLC, cross-provider reconciliation, licensing and an immutable hashed snapshot are validated. Phase 2 remains provisional/blocked for S3 engine revalidation; S0 and CASH-ONLY remain unexecuted. This work does not start Phase 1C or unblock Phase 3.

## Approved checkpoint — frozen universe and no-payment data path — 2026-12-09

The user approved fixing a checkpoint for the frozen cross-asset research universe and the provider/no-payment analysis. This checkpoint freezes only the 19 ETF instruments plus the separate BTCUSD extension; it does not approve a provider, purchase, portfolio change, strategy selection, or live trading.

The no-payment provider assessment is documented in `docs/FREE_PROVIDER_STRATEGY_2026-12-09.txt`. **Twelve Data Basic (USD 0/month) is the leading free candidate** for daily historical research, subject to authenticated coverage and data-quality validation. Its published Basic tier provides 8 API credits/minute and 800/day; daily equity/ETF history is stated to be available from first trading date for most symbols, with a 5,000-record per-request limit. The new probe requests split-adjusted, dividend-unadjusted OHLC (`adjust=splits`) and prints coverage metadata only; it does not persist or expose raw bars. The personal Basic licence is internal/non-display only.

Implementation added:
- `scripts/validate_twelve_data_coverage.py` — 19 ETF + BTC/USD history probe; BTC is split into two date windows to respect the 5,000-row cap.
- `tests/test_twelve_data_coverage.py` — offline semantic, currency, adjustment, duplicate-date and credential-safety tests.
- `.github/workflows/twelve-data-coverage.yml` — offline tests on pushes; authenticated check only on manual dispatch using the `TWELVE_DATA_API_KEY` repository secret.

Offline tests passed 11/11 in run [48241411923](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48241411923) after the USD-currency gate was added. A subsequent timezone-default request adjustment was made; its latest rerun is queued in [48241566657](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48241566657), so verify that run before treating the latest code revision as fully validated. Authenticated Twelve Data coverage has NOT been launched: push-triggered runs deliberately skip API calls, and their results do not establish whether TWELVE_DATA_API_KEY is configured. A manual dispatch checks for the secret before querying. No raw market data were downloaded or backtests run.

Free-provider comparison: Tiingo Starter has a five-year history allowance and remains inconclusive for current quotes after HTTP 429; EODHD passed basic symbol bars but only returned approximately one year; Alpha Vantage free limits full daily history to premium; Yahoo's unofficial automated chart access is not a suitable compliant pipeline; Stooq's current browser/key gating is unreliable. No paid upgrade is recommended or authorized.

A one-time Tiingo follow-up check is scheduled for approximately 2026-12-09 04:08 Chile time (07:08 UTC), after the last rate-limited run at 05:58:23 UTC. The connected GitHub integration can inspect Actions but cannot dispatch workflow_dispatch; if no authenticated run exists at that time, the user will be prompted to launch Actions -> Tiingo market-data coverage -> Run workflow manually. No push-based quota-consuming retry is configured.

Phase 2 remains PROVISIONAL / BLOCKED for S3 engine revalidation. S0 and CASH-ONLY remain unexecuted. Do not start cross-asset backtests until the free provider's historical coverage, split-adjustment behavior, cross-source samples, licence and immutable private snapshot are validated. Phase 1C remains proposed only; Phase 3 remains blocked.


## Tiingo post-reset check — 2026-12-09

The hourly reset after the last rate-limited authenticated run has passed. Run 19 (workflow `.github/workflows/tiingo-coverage.yml`) finished at 2026-12-09 05:58:23 UTC; its log recorded HTTP 429 responses for all 20 frozen instruments (19 ETFs + BTCUSD), with 0/20 passing. The approximate one-hour reset point was 06:58:23 UTC.

A repository Actions history review performed after that reset found no subsequent `workflow_dispatch` run for Tiingo. Later workflow executions were `push` events and, by design, ran offline tests only; they do not establish authenticated coverage. The user must manually launch [Tiingo market-data coverage](https://github.com/asotomayorb/portfolio-strategy-lab/actions/workflows/tiingo-coverage.yml) using Actions → Run workflow. The connected GitHub integration can inspect runs but cannot dispatch `workflow_dispatch`. No retry, API request, or commit was generated to consume quota. Tiingo remains NOT APPROVED until all 20 instruments pass the unchanged positive-price and timezone-aware timestamp gate.


## Authenticated free-provider coverage check — 2026-12-09

The user manually launched both authenticated provider workflows after the Tiingo hourly reset. Results on commit `25f8d93a518873e60b0bf22058759cd166d8bcf4`:

- **Tiingo current reference-price coverage: PASS, 20/20.** Manual workflow run [48253231486](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48253231486) completed successfully at 2026-12-09 07:37:16 UTC. All 19 ETFs and BTCUSD returned a positive reference price and timezone-aware timestamp; BTCUSD now returns usable `priceData.close` with the requested 5-minute resampling. This resolves the prior BTC field/shape issue and the post-reset quota uncertainty for this run. It validates REST reference-price availability only, not WebSocket continuity/latency, executable NBBO, historical-depth entitlement, or the 19-ETF long-history study. Tiingo Starter's five-year history limitation remains disqualifying for the planned history from 2007.
- **Twelve Data authenticated history: NOT RUN; blocked by missing secret.** Manual workflow run [48254672876](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48254672876) completed with failure in the secret-check step because repository secret `TWELVE_DATA_API_KEY` is not configured. The authenticated provider requests were skipped; this is not a Twelve Data coverage failure. Its offline tests passed. Next action: add a free Twelve Data API key as repository Actions secret `TWELVE_DATA_API_KEY`, then manually rerun [Twelve Data Basic historical coverage](https://github.com/asotomayorb/portfolio-strategy-lab/actions/workflows/twelve-data-coverage.yml). Never paste the key into chat or commit it.

**Provider status:** Tiingo is validated for current REST reference prices for this frozen 20-symbol universe, but is not the historical research source. Twelve Data Basic remains the leading no-payment candidate for long daily history, but is unvalidated until its authenticated 20-symbol run reports actual first/last dates, freshness, duplicates, valid OHLC, USD metadata, and the common ETF start. Do not start cross-asset backtests or approve either provider for broader app use yet. After Twelve Data passes, reconcile split-adjusted OHLC against an independent source and preserve an immutable private snapshot under the provider's licence.

Files changed in this step: `README.md` only. No workflow, research logic, dependencies, or Render configuration changed. Status: **[PENDIENTE: configure TWELVE_DATA_API_KEY and complete authenticated Twelve Data historical coverage]**.

## Twelve Data first authenticated history probe and correction — 2026-12-09

The first authenticated Twelve Data Basic run [48257155606](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48257155606) confirmed that the `TWELVE_DATA_API_KEY` secret is available and API requests execute. The run failed the coverage gate, not authentication:
- 18/19 ETFs passed. EEM returned exactly 5,000 rows with 1,494 duplicate dates and first valid date 2012-12-31; this response is treated as potentially truncated and is not accepted.
- BTC/USD returned 3,391 valid OHLC rows from 2017-08-28 through 2026-12-09, with no invalid or duplicate rows. Its equity-style `currency` metadata field was null, so the original USD gate failed; no currency is inferred from the pair name alone.
- The other 18 ETF history responses were USD-denominated, had valid OHLC, no duplicate dates, and latest bars dated 2026-12-08 (one calendar day old).

Corrective changes were made without changing the frozen universe or study definitions:
- `scripts/validate_twelve_data_coverage.py`: split each ETF history request into 2007-12-01–2016-12-31 and 2017-01-01–latest windows; reject any individual response at the 5,000-row ceiling; recognize BTC/USD only when explicit quote-currency metadata confirms USD.
- `tests/test_twelve_data_coverage.py`: added tests for bounded windows, response-cap rejection and explicit crypto quote currency. Offline suite passed 14/14 in run [48258107185](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48258107185). The authenticated job was skipped because this was a push-triggered run.
- `docs/FREE_PROVIDER_STRATEGY_2026-12-09.txt`: records the observed failure, corrective gates and revised request budget (40 paced requests per authenticated run).

**Next action:** manually rerun [Twelve Data Basic historical coverage](https://github.com/asotomayorb/portfolio-strategy-lab/actions/workflows/twelve-data-coverage.yml) on the corrected main branch. Confirm 20/20 pass, common ETF start, freshness, zero duplicates/invalid rows, explicit BTC/USD quote currency and no response at the 5,000-row cap. If EEM still reports duplicates after partitioning, investigate provider data quality; do not deduplicate silently. Then reconcile split-adjusted OHLC against an independent source and known split events before acquiring an immutable private snapshot. No raw bars were downloaded or persisted, no backtests were run, and no provider is approved yet.

Files changed in this step: `scripts/validate_twelve_data_coverage.py`, `tests/test_twelve_data_coverage.py`, `docs/FREE_PROVIDER_STRATEGY_2026-12-09.txt`, and `README.md`. No dependencies, strategy logic, or Render configuration changed. Status: **[PENDIENTE: authenticated rerun of the corrected Twelve Data probe and independent OHLC reconciliation]**.


## Twelve Data technical checkpoint — 2026-12-09
The user approved a checkpoint for the corrected Twelve Data coverage validator and its 14 passing offline tests. This checkpoint covers only the technical correction; it does NOT approve Twelve Data as a historical-data provider.

The corrected authenticated workflow was manually dispatched as run 18 (48258908224) on 2026-12-09. At the time of this README update, authentication and all 14 offline tests had passed, while the authenticated historical-coverage job was still running. No coverage result is inferred before that job completes.

Files covered by the technical checkpoint: scripts/validate_twelve_data_coverage.py, tests/test_twelve_data_coverage.py, docs/FREE_PROVIDER_STRATEGY_2026-12-09.txt, and README.md. No strategy, backtest, dependency, or Render configuration was changed.

[COMPLETED: technical validator correction checkpoint recorded; PENDING: inspect terminal result of authenticated run 18 and independently reconcile OHLC coverage before any provider approval.]


## Twelve Data authenticated rerun result — 2026-12-09 (run 18)

Corrected authenticated workflow [run 18](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48258908224) completed with **failure**. Authentication succeeded and the offline suite passed 14/14. The live history gate rejected the dataset:

- EEM remains invalid after the two-window partition: 6,379 rows, 6,379 valid OHLC rows, **1,615 duplicate dates**, first valid date 2008-01-02, latest 2026-12-08. No silent deduplication was applied. The prior 5,000-row cap issue is no longer present, but the duplicate-date problem persists and is worse than in the first probe.
- BTC/USD passed: 3,391 valid OHLC rows, no duplicates, first date 2017-08-28, latest 2026-12-09; quote-currency metadata explicitly reports “US Dollar”.
- Other ETF histories returned valid OHLC, USD metadata, no response-cap hits, and latest bars dated 2026-12-08. EMB begins 2007-12-19 and DBC 2008-01-02; the computed common ETF start is 2008-01-02 and the required common-window gate remains false.
- All latest bars meet the five-calendar-day freshness limit. The overall history validity gate is false because EEM fails, and the expected ETF common-window gate is false.

**Decision:** Twelve Data Basic is **NOT APPROVED** for this study. Do not backtest, persist a production snapshot, or weaken the duplicate/common-window gates to force a pass. Next investigate EEM's duplicate dates and the common-start criterion independently, preserving the raw provider response only in a private, licence-compliant diagnostic environment if permitted. Then reconcile split-adjusted OHLC against an independent source, verify licensing, and confirm a reproducible clean history before any provider approval.

Files changed in this step: `README.md` only. No validator, tests, strategy, dependencies, or Render configuration changed. Status: **[PENDIENTE: diagnose EEM duplicate dates and ETF common-window failure; independently reconcile OHLC and licensing before provider approval]**.


## EEM replacement candidate diagnostic — 2026-12-09

EEM's 1,615 duplicate-date failure remains unresolved; the frozen 19-ETF universe has NOT been changed. Added VWO (Vanguard FTSE Emerging Markets ETF) as a diagnostic-only replacement candidate. VWO provides broad emerging-markets equity exposure but tracks a FTSE index rather than EEM's MSCI index, so it is a proxy rather than an identical benchmark.

Implementation: `scripts/validate_twelve_data_coverage.py` now probes VWO using the same two bounded history windows and reports it separately as `replacement_candidate_results`. VWO is excluded from `ETF_SYMBOLS`, the frozen common-start calculation and the provider pass/fail gate. The additional two requests bring the full diagnostic run to 42 paced requests (~6 minutes); no authenticated VWO request has yet been made.

Validation: push workflow run [48262310204](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48262310204) passed **16/16 offline tests**. Authenticated coverage was skipped because this was a push-triggered run. No live VWO data, raw bars, or replacement approval are inferred.

Files changed: `scripts/validate_twelve_data_coverage.py`, `tests/test_twelve_data_coverage.py`, `docs/FREE_PROVIDER_STRATEGY_2026-12-09.txt`, and `README.md`. No strategy, backtests, dependencies, or Render configuration changed.

Next action: manually run [Twelve Data Basic historical coverage](https://github.com/asotomayorb/portfolio-strategy-lab/actions/workflows/twelve-data-coverage.yml) to test VWO. Evaluate its actual history start, freshness, OHLC validity, duplicate dates, USD metadata and response-cap status. If clean, independently reconcile OHLC and confirm licensing before asking the user to approve replacing EEM. **[PENDIENTE: authenticated VWO candidate coverage and independent reconciliation; EEM remains frozen and unresolved.]**


## Twelve Data authenticated VWO diagnostic — 2026-12-09 (run 25)

Manual authenticated workflow [run 25](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48262716183) completed with **failure** overall. Authentication succeeded; offline tests passed **16/16**. The replacement-candidate probe itself reports VWO as clean under the current coverage checks: 4,784 rows, 4,784 valid OHLC rows, 0 invalid rows, 0 duplicate dates, first valid date 2007-12-03, latest bar 2026-12-08 (1 calendar day old), USD metadata, no response-cap hit, and `coverage_pass: true`.

The overall failure is not caused by VWO. The frozen-universe gate still rejects EEM: 6,379 valid rows but **1,615 duplicate dates**, first valid date 2008-01-02, latest 2026-12-08, and `coverage_pass: false`. The computed ETF common start remains 2008-01-02 and `expected_etf_common_window_pass: false`. Thus this run establishes VWO as a promising diagnostic candidate only; it does NOT approve Twelve Data Basic, authorize replacing EEM, or change the frozen 19-ETF universe. VWO tracks FTSE rather than MSCI, and still requires independent OHLC reconciliation, split-adjustment review, licensing verification, and explicit user approval before any universe change. Do not backtest or persist a production snapshot from this run.

Files changed in this step: `README.md` only. No code, tests, strategy, dependencies, or Render configuration changed. **[PENDIENTE: investigate EEM duplicate dates and common-window gate; independently reconcile VWO OHLC and licensing before considering a replacement or provider approval.]**


## Checkpoint — VWO diagnostic accepted; EEM isolation in progress — 2026-12-09

**Checkpoint scope:** record only that VWO passed the Twelve Data Basic coverage diagnostic in authenticated Actions run [48262716183](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48262716183): 4,784 valid OHLC rows, zero invalid rows, zero duplicate dates, first valid date 2007-12-03, latest bar 2026-12-08, USD metadata, and no response-cap hit. Offline validation at that checkpoint passed 16/16. This checkpoint does NOT approve Twelve Data Basic, does NOT approve replacing EEM, and does NOT change the frozen 19-ETF universe. VWO tracks FTSE rather than MSCI and remains a diagnostic proxy only. No backtests or production snapshot are authorized.

**Follow-on investigation implemented:** code review identified that the common-start threshold was incorrectly set to 2008-01-01, a non-trading New Year's Day. The expected first US trading session of 2008 is 2008-01-02, matching the observed common ETF start (DBC is the limiting series). Updated the threshold to 2008-01-02 without relaxing duplicate, OHLC, currency, freshness, or response-cap checks. Added per-request-window aggregate diagnostics (row counts, invalid rows, duplicate counts, and first/last valid dates) so the next authenticated run can isolate which EEM window contains duplicate dates; raw prices remain unlogged and unpersisted.

Validation: Twelve Data push run [48264823427](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48264823427) passed **18/18 offline tests**. The authenticated job was correctly skipped on push; a new manual dispatch is required to obtain the per-window EEM diagnostic. Previous authenticated result remains: EEM has 1,615 duplicate dates and fails its symbol gate. VWO remains clean at the coverage-metadata level, but still requires independent OHLC reconciliation, split-adjustment review, licensing verification, and explicit approval before any universe change. Twelve Data remains NOT APPROVED; do not backtest or persist production data.

Files modified in this follow-on: `scripts/validate_twelve_data_coverage.py`, `tests/test_twelve_data_coverage.py`, `docs/FREE_PROVIDER_STRATEGY_2026-12-09.txt`, and `README.md`. No strategy, portfolio universe, dependencies, or Render configuration changed. **[PENDIENTE: manually dispatch authenticated coverage to inspect EEM's per-window duplicate distribution; then reconcile VWO/EEM OHLC independently and review licensing before any provider or universe decision.]**

## Twelve Data authenticated rerun — EEM duplicates persist in both windows — 2026-12-09

Manual authenticated workflow [run 48294113835](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48294113835) completed with failure. The authenticated-coverage job failed; offline-tests succeeded. The corrected common-start gate now passes: `etf_common_start` = 2008-01-02 and `expected_etf_common_window_pass` = true. All latest bars are within the freshness limit.

EEM remains the sole identified blocker in the frozen ETF panel: 6,379 valid OHLC rows, zero invalid rows, but 1,615 excess rows on repeated dates. The new per-window diagnostics localize the issue to BOTH provider responses:
- 2007-12-01 through 2016-12-31: 3,052 valid rows, 785 excess duplicate rows, first/last dates 2008-01-02 / 2016-12-30.
- 2017-01-01 onward: 3,327 valid rows, 830 excess duplicate rows, first/last dates 2017-01-03 / 2026-12-08.

The diagnostic field `duplicate_dates` counts excess rows beyond one row per date, not the number of distinct affected dates. The current report does not yet distinguish exact repeated OHLC bars from conflicting OHLC values on the same date; do not deduplicate or accept these rows until that distinction is tested. VWO continues to pass coverage separately (4,784 valid rows, zero invalid/excess duplicate rows, first date 2007-12-03, latest 2026-12-08), but remains diagnostic-only and is not an approved EEM substitute. The 19-ETF universe remains frozen; Twelve Data remains NOT APPROVED. No backtests or production snapshots are authorized.

Files changed in this step: `README.md` only. No code, tests, strategy, dependencies, or Render configuration changed. **[PENDIENTE: determine whether EEM repeated dates contain identical or conflicting OHLC bars without exposing raw prices; independently reconcile candidate OHLC and review Twelve Data licensing before any provider or universe decision.]**



## EEM duplicate OHLC identity diagnostic — 2026-12-09

The latest authenticated Twelve Data run [48294113835](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48294113835) failed the strict coverage gate: EEM has 1,615 excess duplicate rows split across both request windows. The prior report counted duplicates but did not establish whether repeated dates carry identical OHLC values or conflicting values. The frozen universe and strict duplicate rejection remain unchanged; no deduplication, backtest, production snapshot, provider approval, or EEM replacement is authorized.

Implemented a metadata-only diagnostic in `scripts/validate_twelve_data_coverage.py`. Both per-window and whole-symbol summaries now report duplicate-date groups, identical-OHLC excess rows, and conflicting duplicate-date groups. No raw prices are printed or persisted. Added offline tests in `tests/test_twelve_data_coverage.py` covering identical rows, conflicting rows, and price-free summary output. Updated `docs/FREE_PROVIDER_STRATEGY_2026-12-09.txt` with the diagnostic scope and strict-gate constraint.

The new changes have not yet been validated by a completed GitHub Actions test run. Next: verify the push-triggered offline suite; if it passes, manually dispatch the authenticated Twelve Data workflow and inspect EEM's new per-window identity counts. Even if all duplicates prove identical, do not deduplicate or accept EEM without an explicit, documented provider-data policy and independent reconciliation. VWO remains diagnostic-only and requires independent OHLC/split reconciliation, licensing review, and explicit user approval before replacing EEM.

Files changed: `scripts/validate_twelve_data_coverage.py`, `tests/test_twelve_data_coverage.py`, `docs/FREE_PROVIDER_STRATEGY_2026-12-09.txt`, and `README.md`. No strategy definitions, frozen universe, dependencies, Render configuration, or production data changed. **[PENDIENTE: validate new offline tests in GitHub Actions, then run authenticated duplicate-identity diagnostics and reconcile candidate OHLC/licensing.]**



## EEM duplicate OHLC identity diagnostic — offline validation passed — 2026-12-09

The diagnostic implementation from commit `cc1750adf0174b60857063557b159afbac0dce74` was validated by the push-triggered Twelve Data workflow [run 36](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48297773294). The offline job completed successfully: **20/20 tests passed** in 0.14 seconds. The authenticated-coverage job was skipped, as expected for a push event; this run provides no new market-data result.

The new tests verify classification of identical versus conflicting OHLC duplicates, symbol/window aggregate reporting, and that diagnostic output contains counts rather than price fields. The strict duplicate rejection gate remains unchanged. No deduplication, data approval, universe change, backtest, or production snapshot is authorized.

Next required action: manually launch [Twelve Data Basic historical coverage](https://github.com/asotomayorb/portfolio-strategy-lab/actions/workflows/twelve-data-coverage.yml) from GitHub Actions → Run workflow on the latest main branch. The connected GitHub integration can inspect Actions but cannot dispatch this manual workflow. After completion, inspect EEM's whole-symbol and per-window counts for identical-OHLC excess rows versus conflicting duplicate-date groups. Regardless of the outcome, keep EEM rejected until a documented provider-data policy and independent OHLC reconciliation are complete. VWO remains diagnostic-only.

Files modified in this step: `README.md` only. No strategy, provider settings, dependencies, Render configuration, or production data changed. **[PENDIENTE: authenticated Twelve Data duplicate-identity run and independent OHLC/licensing reconciliation.]**


## Twelve Data duplicate-identity authenticated result — 2026-12-09 (run 48298133435)

The manual authenticated workflow [run 48298133435](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48298133435) completed with failure in the strict history-validation step. Authentication and API access succeeded; the offline validator suite passed **20/20** in 0.17 seconds. The failure is a data-quality gate, not a missing-secret or test failure.

The new duplicate-identity diagnostics establish that EEM contains BOTH exact repeated OHLC rows and conflicting OHLC values on repeated dates:
- Whole symbol: 6,379 valid OHLC rows, 1,615 excess duplicate rows across 1,615 duplicate-date groups; **1,011 identical-OHLC excess rows** and **604 conflicting duplicate-date groups**.
- 2007-12-01 to 2016-12-31: 3,052 rows; 785 duplicate-date groups, 504 identical-OHLC excess rows, 281 conflicting groups.
- 2017-01-01 onward: 3,327 rows; 830 duplicate-date groups, 507 identical-OHLC excess rows, 323 conflicting groups.
- EEM has zero invalid OHLC rows, USD metadata, first date 2008-01-02 and latest bar 2026-12-08. Its coverage gate correctly remains false because of duplicate dates.

This resolves the identity question: the duplicates are not merely harmless exact copies. **604 date groups have conflicting OHLC values**. Do not deduplicate either class, select one conflicting row, or weaken the strict gate. EEM remains rejected and the frozen 19-ETF universe remains unchanged.

The common ETF start gate passes at 2008-01-02. The diagnostic VWO candidate again passes its coverage checks (4,784 valid rows, zero invalid or duplicate rows, first date 2007-12-03, latest 2026-12-08), but remains a non-equivalent FTSE-index proxy, not an approved replacement. Twelve Data Basic remains NOT APPROVED pending independent OHLC/split reconciliation and licensing review. No backtests or production snapshots are authorized.

Files changed in this step: `README.md` only. No code, tests, strategy, universe, dependencies, or Render configuration changed. **[PENDIENTE: investigate why Twelve Data returns conflicting EEM OHLC values on duplicate dates; independently reconcile EEM/VWO against a separate source and verify licensing before any provider or universe decision.]**


## Approved EEM replacement and emerging-markets bias control — 2026-12-09

The user authorized removing EEM from the active research data panel. EEM is quarantined, not repaired or deduplicated: authenticated Twelve Data diagnostics found 1,615 excess duplicate rows, including 604 duplicate-date groups with conflicting OHLC. The historical EEM-based Phase 2E external-universe result and frozen protocol remain preserved as legacy evidence; neither is rewritten or presented as a clean rerun.

**Active coverage-panel change:** VWO replaces EEM in the existing 19-ETF panel. VWO is a broad emerging-markets proxy tracking FTSE rather than MSCI. Its prior authenticated diagnostic passed coverage metadata (4,784 valid OHLC rows, zero invalid/duplicate rows; first date 2007-12-03; latest 2026-12-08), but this does not establish independent price accuracy or approve Twelve Data.

**Bias control:** IEMG is added as a parallel diagnostic proxy, not as an additional active ETF. It tracks an MSCI emerging-markets IMI index, providing an alternate index-family construction. A prospective Phase 2E external-universe sensitivity is specified in `docs/PHASE2E_EM_PROXY_SENSITIVITY_PROTOCOL_2026-12-09.txt` and implemented in `scripts/run_phase2e_em_proxy_sensitivity.py`. It compares (A) 11 unchanged external ETFs + VWO, (B) 11 unchanged + IEMG, and (C) 11 unchanged + both proxies split equally inside the original 1/12 emerging-markets sleeve. Each variant retains 95% invested / 5% cash, so adding a second proxy does not double the EM allocation. Actual inception/coverage differences are preserved; no synthetic prehistory is allowed.

The Phase 2 development allocation in `portfolio_allocation.csv` does not contain EEM and is unchanged. S1-S4, leave-one-asset-out tests, S0/CASH-ONLY definitions, bootstrap sample and all historical Phase 1/Phase 2 results remain untouched. The original Phase 2E protocol remains frozen; the new proxy comparison is a separately identified prospective sensitivity, not a retroactive modification.

Implementation: `scripts/validate_twelve_data_coverage.py` now tests VWO in the active 19-ETF panel and reports IEMG separately; `tests/test_twelve_data_coverage.py` updates the coverage and equal-EM-sleeve assertions; the free-provider strategy note and research map record the decision. The push-triggered GitHub Actions test run [48302148854](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48302148854) was still installing dependencies when this entry was written; no test pass is claimed. No backtest, raw-data persistence, or production snapshot was run or authorized.

**Remaining gates:** validate the new offline tests; obtain clean authenticated IEMG coverage; independently reconcile split-adjusted VWO/IEMG OHLC against a second source and representative split events; verify data licensing before any external data acquisition/backtest. Twelve Data Basic remains **NOT APPROVED**.

Files modified: `scripts/validate_twelve_data_coverage.py`, `tests/test_twelve_data_coverage.py`, `docs/PHASE2E_EM_PROXY_SENSITIVITY_PROTOCOL_2026-12-09.txt` (new), `scripts/run_phase2e_em_proxy_sensitivity.py` (new), `docs/FREE_PROVIDER_STRATEGY_2026-12-09.txt`, `docs/README_RESEARCH_MAP.txt`, and `README.md`. No Phase 2 development allocation, strategy definitions, dependencies, Render configuration, historical results, or production data changed. **[PENDIENTE: validate offline tests, then independently reconcile VWO/IEMG OHLC and licensing before any proxy backtest or provider approval.]**


## Master-20 reconstruction architecture — 2026-12-09

The user approved a new prospective research architecture documented in [docs/MASTER20_RECONSTRUCTION_ARCHITECTURE_2026-12-09.txt](docs/MASTER20_RECONSTRUCTION_ARCHITECTURE_2026-12-09.txt). It systematically represents the current 20-asset coverage universe (19 ETFs + BTC/USD) through three distinct tiers: comparable core, Master-20 extended coverage, and asset-class panels. BTC is handled separately for its 24/7 calendar.

This is a new research track, not a retroactive expansion of historical Phase 1/1B/2 or frozen Phase 2E. Historical results remain legacy evidence; integrity reruns and new prospective tests must have separate identifiers and artifacts. The Phase 2 user-specific allocation and S1-S4 definitions remain unchanged. The architecture defines stage participation, asset classifications, return/price conventions, holdout and leakage controls, BTC calendar handling, data/licensing gates and required reporting.

**No backtests, production snapshots, provider approval, Phase 2 allocation changes, or Render changes are authorized by this architecture approval.** Twelve Data Basic remains NOT APPROVED. Pending gates are offline test validation, authenticated IEMG coverage, independent VWO/IEMG OHLC and split reconciliation, and licensing verification.

Files added/modified: `docs/MASTER20_RECONSTRUCTION_ARCHITECTURE_2026-12-09.txt` (new), `docs/README_RESEARCH_MAP.txt`, and `README.md`. No strategy code, historical protocol, portfolio allocation, dependencies, production data, or Render configuration changed. **[PENDIENTE: complete the existing data/test/licensing gates; then freeze the R1 coverage protocol and request separate authorization before any Master-20 backtest.]**


## Checkpoint — Master-20 architecture approved; R1 protocol registered — 2026-12-09

**Checkpoint fixed at user request.** The approved architecture is recorded in `docs/MASTER20_RECONSTRUCTION_ARCHITECTURE_2026-12-09.txt` (architecture commit `829d3259c0773b825fc81ca72da93256c8562a72`). This checkpoint freezes the research-governance design only: Master-20 coverage representation, tiered comparable/core/extended/class panels, legacy-vs-integrity-rerun-vs-prospective separation, BTC calendar controls, holdout/leakage rules, and data/licensing gates. It does not certify data eligibility or authorize any backtest.

**Next protocol registered:** `docs/RECON20_R1_DATA_COVERAGE_PROTOCOL_2026-12-09.txt` defines the 20-instrument metadata schema, hard validation rules, independent OHLC/split reconciliation, eligibility states, outputs and execution order. `docs/README_RESEARCH_MAP.txt` indexes both protocols. R1 is an inventory/integrity stage only. No market-data retrieval or backtest was initiated.

**Validation status:** existing GitHub Actions run [48302148854](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48302148854) remains in progress. Its `pytest -q --durations=10` step completed successfully, but later legacy Phase 1 workflow stages were still running; job logs were unavailable (404 while active). Do not interpret this as a completed workflow or as validation of a newly implemented R1 validator (none has been added yet).

Current gates: choose/review an independent data source and its licence/adjustment semantics; then implement R1 schema and synthetic-fixture offline tests; validate CI; obtain separate authorization before authenticated retrieval; reconcile the full Master-20 and freeze eligibility. EEM remains quarantined, VWO provisional, IEMG diagnostic-only, other Master-20 assets not yet assessed under R1, and Twelve Data Basic remains NOT APPROVED. No strategy, historical protocol/result, Phase 2 allocation, dependency, production data or Render configuration changed.

Files added/modified in this step: `docs/RECON20_R1_DATA_COVERAGE_PROTOCOL_2026-12-09.txt` (new), `docs/README_RESEARCH_MAP.txt`, and `README.md`. **[PENDIENTE: review independent-source licensing/methodology and implement/test R1 schema before any new data retrieval or backtest.]**


## RECON-20 R1 — independent provider screen — 2026-12-09

A public-documentation provider comparison is recorded in [docs/RECON20_R1_PROVIDER_SCREEN_2026-12-09.txt](docs/RECON20_R1_PROVIDER_SCREEN_2026-12-09.txt). No source is selected or approved. EODHD is the leading candidate for private validation, but its personal-use terms do not automatically permit public derived reports; written clarification is required. OHLC.io has useful adjustment/versioning and coverage metadata, but Developer has no crypto and only five years, while Pro has 15 years and internal-use rights; public derived-output permissions require clarification. Massive/Polygon publication is restricted without written permission. Automated Yahoo collection and Stooq remain unaccepted.

No subscription, API key, provider retrieval, raw data persistence, backtest, or provider approval was initiated. Twelve Data Basic remains NOT APPROVED.

The existing Actions run [48302148854](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48302148854) remains in progress. The offline pytest step, Phase 1 robustness, walk-forward, parameter/universe sensitivity, cost/slippage sensitivity and external-universe validation steps are complete; statistical bootstrap is still running, followed by artifact uploads. This workflow is the legacy Phase 1 workflow and is not validation of a new R1 validator.

Files added/modified in this provider-screen step: `docs/RECON20_R1_PROVIDER_SCREEN_2026-12-09.txt` (new), `docs/README_RESEARCH_MAP.txt`, and `README.md`. No strategy code, historical protocol/result, portfolio allocation, dependencies, production data, or Render configuration changed. **[PENDIENTE: obtain written licensing clarification and ticker-level coverage evidence; implement and validate R1 schema/tests before any new data retrieval or backtest.]**


## RECON-20 R1 — EODHD vs Twelve Data provider decision review — 2026-12-09

The provider comparison was revisited against current official pricing and licensing documentation. **Operational recommendation: stop spending further effort trying to qualify Twelve Data Basic as the primary Master-20 historical source; prioritize EODHD's paid EOD Historical All-World plan for a private R1 validation, subject to coverage and licensing gates.** This is a candidate priority, not provider approval or authorization to subscribe/retrieve data.

Reasons:
- Twelve Data's authenticated Basic history test exposed unresolved EEM duplicate-date defects, including 604 groups with conflicting OHLC. The provider remains NOT APPROVED; preserve diagnostics and do not deduplicate or use it as the primary source.
- EODHD's free tier is inadequate for the target history (one year in the prior authenticated test), but its paid EOD Historical All-World plan currently advertises 30+ years of EOD data for global ETFs and crypto, at USD 19.99/month (monthly billing) / USD 199/year. Actual history is ticker-dependent and must be verified across all 20 instruments before purchase or use.
- EODHD explicitly permits an individual's private quantitative research, backtesting and cross-provider quality checks under personal use, provided neither data nor results are shared. The public repository creates a separate restriction: derived rankings, signals and backtest statistics must not be published under a personal plan without a licensing assessment. Keep vendor bars and derived outputs private unless the applicable licence explicitly permits publication.
- The EODHD provider screen remains subject to symbol mapping (especially BTC/USD), native calendar, OHLC adjustment/split semantics, history coverage, source lineage and independent split-event reconciliation.

No subscription, API key, authenticated retrieval, data persistence, backtest, provider approval, strategy change or Render change was made. Existing RECON-20 R1 protocol and Master-20 universe remain unchanged.

Files modified: `README.md` only. **[PENDIENTE: decide whether to authorize a paid EODHD sample/coverage validation under a private-results workflow; verify ticker-level coverage and adjustment methodology before any subscription or retrieval.]**


## RECON-20 R1 — no-payment independent data-source review — 2026-12-09

Extended the independent provider screen in `docs/RECON20_R1_PROVIDER_SCREEN_2026-12-09.txt`. **No complete free independent source has been found for long-history daily OHLC across all 20 Master-20 instruments with compatible adjustment semantics and adequate retention rights. No free provider is approved.**

Current staged route:
- Keep Twelve Data Basic quarantined as a candidate only; it remains NOT APPROVED because EEM contains conflicting duplicate OHLC groups.
- Tiingo Starter is the strongest documented no-payment candidate for a recent overlapping ETF OHLC cross-check: USD 0/month, 500 unique symbols/month, 1,000 requests/day, but only five years of history and Internal Use Only rights. Exact ticker availability and crypto access still need confirmation.
- Alpha Vantage remains conditional: its standard free quota is 25 requests/day and documentation describes full daily history, but free-key entitlement for `outputsize=full` must be tested; adjusted daily history is premium.
- IBKR TWS historical bars could provide account-specific corroboration for ETFs/crypto only if the user's market-data permissions cover the instruments. It is not assumed free and is not a universal independent feed.
- ETFIQ is not independent of Tiingo for its documented ETF series; MarketParquet's full archive costs USD 79; CoinGecko Demo is limited to one year and does not provide equivalent BTC OHLC; Dukascopy ETF CFDs are not interchangeable with underlying ETF exchange OHLC.

Next R1 action: test Tiingo ticker/crypto eligibility and Alpha Vantage free-key full-history entitlement without downloading/persisting market data; obtain confirmation of IBKR permissions only if needed. If no free route clears coverage and rights, compare a limited one-month EODHD validation against the cost rather than silently weakening R1. No subscription, API key, authenticated retrieval, raw-data persistence, backtest, or provider approval occurred.

Files modified: `docs/RECON20_R1_PROVIDER_SCREEN_2026-12-09.txt`, `README.md`. No strategy code, protocols, universe, dependencies, or Render configuration changed. **[PENDIENTE: verify Tiingo/Alpha Vantage entitlement and exact Master-20 ticker coverage; decide whether an IBKR sample is available under existing permissions.]**

## RECON-20 R1 — IBKR account availability — 2026-12-09

The user confirmed that they already have an IBKR account. This makes an account-specific IBKR historical-data sample a practical no-new-provider-cost candidate to investigate, but it does **not** establish that the account has the required market-data subscriptions, API historical-data permissions, or coverage for all 20 Master-20 instruments. IBKR documentation states that historical API data typically requires the relevant market-data subscription and that on-platform entitlements may differ from off-platform/API rights.

Next action: inspect the user's existing market-data subscriptions and confirm TWS/API historical-bar access for representative Master-20 ETFs and BTC/USD before requesting any sample. Do not assume delayed TWS charts imply API access. If accessible, test a small, explicitly authorized sample for symbol mapping, native calendar, split/dividend adjustment semantics, history depth and independent OHLC reconciliation. Keep IBKR as a candidate corroboration source only; do not approve it as the sole Master-20 source or start a backtest.

No account connection, credentials, API request, data retrieval, subscription purchase, raw-data storage, or backtest was performed. No strategy, universe, dependencies, or Render configuration changed. **[PENDIENTE: verify existing IBKR market-data subscriptions and TWS/API historical-bar permissions, then assess ticker-level Master-20 coverage and licensing.]**

## RECON-20 R1 — IBKR / Twelve Data / TradingView follow-up — 2026-12-09

The user asked to continue the no-payment source review without requiring them to inspect account settings or provide credentials. The expanded findings are recorded in `docs/RECON20_R1_PROVIDER_SCREEN_2026-12-09.txt`.

- **IBKR:** conditional account-specific corroboration only. Historical API data typically requires the relevant market-data subscription; free on-platform data often does not extend to API/third-party access. Account ownership and visible TWS charts do not establish API entitlement or full Master-20 coverage.
- **Twelve Data Basic:** USD 0 plan currently documents 800 daily API credits, but remains NOT APPROVED as the primary source. EEM remains rejected because the authenticated diagnostic found 604 conflicting duplicate-date groups. Twelve Data may only be reconsidered for separately authorized, limited non-EEM diagnostics; it is not independent validation of itself.
- **Tiingo Starter:** remains the strongest documented no-payment independent recent-overlap candidate, limited to five years and internal-use-only rights; exact ticker/crypto coverage remains unverified.
- **Alpha Vantage:** remains conditional pending proof that a free key returns the required full daily history and acceptable price conventions.
- **TradingView:** excluded from RECON-20 data ingestion, reconciliation and backtesting. Its terms restrict market data to display-only use and prohibit automated extraction/non-display processing absent express authorization. It may be used only as a human visual charting reference, not as a data feed.

No provider is approved. No account was connected, credentials/API keys were requested, market data were retrieved, subscriptions purchased, raw bars or derived metrics stored, or backtests run. R1 remains blocked at source/licensing selection. No strategy, universe, dependencies, or Render configuration changed.

Files modified: `docs/RECON20_R1_PROVIDER_SCREEN_2026-12-09.txt`, `README.md`. **[PENDIENTE: identify a permitted independent no-payment cross-check with verified ticker-level coverage; if none exists, retain the R1 block and compare the cost/licence trade-off for a limited paid validation rather than weakening the gate.]**

## Checkpoint — RECON-20 R1 provider-screen review fixed — 2026-12-09

**Checkpoint fixed at user request.** The documentary review is frozen in docs/RECON20_R1_PROVIDER_SCREEN_2026-12-09.txt (provider-screen checkpoint commit 5d9316cb9fcdca0de54fb32080d798915cad9714). This records the evaluated routes and current exclusions; it does not approve any provider, authorize market-data retrieval, or authorize a backtest.

Refined no-payment assessment:
- **Tiingo Starter + Tiingo Crypto Free** is the only current free candidate worth a bounded entitlement/coverage check. Starter advertises five years of ETF EOD history, 500 unique symbols/month and 1,000 requests/day; Crypto Free advertises 11+ years of EOD prices and aggregate OHLCV. Both are Internal Use Only. Exact symbol entitlement, BTC/USD daily boundary/aggregation, and ETF ticker coverage still need confirmation. It does not provide the full older ETF history required for Master-20.
- **IBKR** remains conditional secondary corroboration only. Free TWS/on-platform data typically do not extend to API/off-platform access; historical API data typically requires the relevant subscriptions and can have symbol-specific history gaps.
- **Twelve Data Basic** remains NOT APPROVED; EEM remains QUARANTINED due to conflicting duplicate OHLC. A Twelve Data non-EEM check is not independent validation.
- **Alpha Vantage Free** is not a long-history solution: free compact output is limited to the latest 100 daily observations; full history and adjusted daily series are premium.
- **OHLC.io Free** cannot cover Master-20; **TradingView** is excluded from automated ingestion and research calculations.

Next action: before any ingestion or retrieval, establish Tiingo Starter/Crypto Free licence applicability to private research, exact Master-20 ticker availability, daily BTC/USD aggregation boundary and permitted retention/output handling. If no token is supplied/authorized, keep this as a documentation-only gate; do not request credentials in chat or infer access. Only after source and licence approval proceed to the R1 schema/offline-validator implementation, then separately authorized private retrieval. No backtest is authorized.

No provider is approved. No account connection, API key, credentials, market data, raw OHLC or derived metrics were requested, retrieved or stored. No subscription, code, dependency, strategy, universe or Render configuration changed. Files modified: docs/RECON20_R1_PROVIDER_SCREEN_2026-12-09.txt, README.md. **[PENDIENTE: confirm Tiingo free ETF/Crypto endpoint entitlements, Master-20 ticker coverage, BTC daily boundary and internal-use licence before implementing ingestion or retrieving data.]**


## RECON-20 R1 — private Tiingo research scope and probe alignment — 2026-12-09

The user clarified that current RECON-20 R1 data and outputs will remain private and will not be published or redistributed. Tiingo's personal/internal-use terms are therefore potentially compatible with the intended research, provided all contractual restrictions on personal use, storage, retention and sharing are followed. Raw vendor bars, API responses, credentials and private derived outputs must never be committed to this public repository or exposed in public Actions logs/artifacts. Public documentation may contain only non-sensitive metadata diagnostics (counts, dates, statuses and non-price fingerprints).

Repository inspection confirmed that the existing Tiingo workflow expects the Actions secret `TIINGO_API_KEY`; the secret value and its configured status cannot be read through the GitHub connection. The workflow will report a missing secret if it is absent. The user indicated that the key should already exist; this has not yet been verified by an authenticated run.

Aligned `.github/workflows/tiingo-coverage.yml` with the current Master-20: VWO replaces quarantined EEM, and BTC/USD remains a separate crypto instrument. The manual diagnostic now requests daily history from 2021-12-09 in addition to reference-price entitlement checks. This is only a bounded endpoint/coverage probe; it does not establish full session completeness, split-adjusted OHLC correctness, independent reconciliation, or R1 eligibility.

Validation: Tiingo workflow push run [48309948434](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48309948434) completed successfully and its offline unit tests passed. As expected for a push event, both the secret check and authenticated API probe were skipped. The broader legacy test workflow [48309948343](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48309948343) was still in progress when recorded; no result is inferred from it.

Files modified: `.github/workflows/tiingo-coverage.yml`, `docs/RECON20_R1_DATA_COVERAGE_PROTOCOL_2026-12-09.txt`, `docs/RECON20_R1_PROVIDER_SCREEN_2026-12-09.txt`, and `README.md`. No API request, market-data retrieval, raw-data persistence, backtest, strategy/universe change, dependency change, or Render configuration change occurred.

**[PENDIENTE: obtain explicit authorization to dispatch the authenticated Tiingo coverage probe; verify whether TIINGO_API_KEY is configured; inspect all 20 instrument endpoint/history responses privately; then implement the complete R1 validator and independent OHLC/split reconciliation before requesting any backtest authorization.]**


## RECON-20 R1 — Tiingo history start corrected before authenticated probe — 2026-12-09

The user flagged that the previous Tiingo request start (2021-12-09) contradicted the agreed long-history research window. Corrected the authenticated diagnostic request to **2007-01-01**, intentionally earlier than the expected 2007-2008 ETF common window so the response can reveal each instrument's actual earliest returned bar rather than truncating the query at the intended comparison start. The diagnostic now records first and last valid daily OHLC dates alongside row counts, without printing or persisting prices.

Master-20 symbol membership remains fixed at 19 ETFs (VWO, not quarantined EEM) plus BTC/USD. BTC remains a separate 24/7 series; its first valid date and actual returned coverage must be reported independently and must not be interpreted against the ETF exchange-calendar start. No pre-inception history may be synthesized.

Validation: Tiingo workflow push run [48310984298](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48310984298) completed successfully with the offline tests passing. The later run [48310990557](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48310990557) also passed the Tiingo unit-test step; as a push-triggered run, its API-secret and authenticated-request steps were skipped. Thus neither run confirms that the secret exists or that Tiingo can return data back to 2007. The broader test run [48310991622](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48310991622) was still queued/in progress when recorded.

The user explicitly authorized the authenticated diagnostic. However, the connected GitHub Actions interface available in this session supports inspecting workflows/runs but does not expose the workflow-dispatch write operation. No authenticated request was launched by this assistant. The workflow is ready for manual dispatch from [Tiingo market-data coverage](https://github.com/asotomayorb/portfolio-strategy-lab/actions/workflows/tiingo-coverage.yml) → **Run workflow** on `main`; it will use the repository secret `TIINGO_API_KEY` if configured. Do not enter or expose the token in chat.

Important entitlement caveat: the previously reviewed Tiingo Starter documentation advertises five years of ETF history. Requesting `startDate=2007-01-01` does not override the account's entitlement. The authenticated response must establish whether the existing key has expanded history access or returns only a recent window. If history is capped near 2021, Tiingo cannot independently validate the agreed 2007-2008-to-present ETF window under that entitlement. Report actual first/last dates per symbol and preserve shorter histories; BTC is assessed separately.

Files modified: `.github/workflows/tiingo-coverage.yml`, `scripts/validate_tiingo_coverage.py`, `tests/test_tiingo_coverage.py`, and `README.md`. No market data was retrieved, no provider was approved, no backtest was run, and no Render configuration changed.

**[PENDIENTE: manually dispatch the authorized Tiingo workflow; verify secret availability and actual per-symbol history bounds from 2007-01-01; assess whether the existing entitlement covers the agreed historical window before any independent reconciliation or backtest.]**

## RECON-20 R1 — Tiingo Starter EOD history interpretation corrected — 2026-12-09

A re-check of Tiingo's current official pricing page corrected an earlier interpretation: **Starter lists 30+ years under Price History Covered**. The separate five-year “History” row belongs to Fundamental Data, not EOD price history. Tiingo's EOD product page advertises the maximum available history for listed tickers and raw/adjusted OHLC plus dividends/splits. Therefore the previous statement that Tiingo Starter's ETF EOD entitlement is capped at five years—and the resulting claim that it cannot reach 2007—was incorrect. Actual first/last dates remain ticker-specific and unverified. Official references: https://www.tiingo.com/pricing and https://www.tiingo.com/products/end-of-day-stock-price-data.

Decision: do not switch to Twelve Data on the basis of the mistaken five-year Tiingo claim. Prioritize the already authorized Tiingo diagnostic from 2007-01-01 across the 19 ETFs, with BTC/USD assessed separately. Twelve Data daily documentation also describes history back to the first trading date for most symbols, but its Basic plan's corporate-action feature limitations and the previously observed EEM conflicting duplicates warrant separate scrutiny; EEM is not part of current Master-20. Compare actual ticker-level coverage, duplicates, missing sessions, raw/split-adjusted OHLC semantics, calendars and licence rights before approving either provider. No provider is approved and no backtest is authorized.

Files modified: `docs/RECON20_R1_PROVIDER_SCREEN_2026-12-09.txt`, `README.md`. No API request, data retrieval, subscription, raw-data storage, strategy/universe change, dependency change or Render change occurred. **[PENDIENTE: inspect authenticated Tiingo first/last valid OHLC dates from 2007-01-01 for all Master-20 instruments; assess BTC/USD separately; then compare Twelve Data only on a controlled non-EEM sample if needed.]**

## RECON-20 R1 — provider checkpoint fixed and execution continued — 2026-12-09

**User-approved Checkpoint:** the corrected Tiingo history interpretation is frozen. Tiingo Starter lists 30+ years under Price History Covered; the separate five-year limit applies to Fundamental Data. The previous statement that Tiingo Starter EOD history cannot reach 2007 is superseded. This checkpoint does not approve Tiingo, Twelve Data, or any other provider and does not authorize a backtest.

Actions review on the preceding repository commit:
- Tiingo push run [48313350098](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48313350098): completed successfully; 17/17 offline tests passed. The API secret/authenticated history steps were skipped because this was a push event. The secret appeared as a masked environment variable in the job log, but no authenticated request was executed and its validity/entitlement remain unverified.
- Twelve Data push run [48313349950](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48313349950): offline suite had 20 passed, 1 failed because pandas was missing from the workflow environment. This is a CI dependency issue, not a provider data-quality result. Updated .github/workflows/twelve-data-coverage.yml to install both pytest and pandas. The authenticated job was skipped; no Twelve Data API request was made.
- Recorded the user-approved checkpoint and execution findings in docs/RECON20_R1_PROVIDER_SCREEN_2026-12-09.txt.

Next execution: manually launch [Tiingo market-data coverage](https://github.com/asotomayorb/portfolio-strategy-lab/actions/workflows/tiingo-coverage.yml) on main using Actions → Run workflow. It requests the 19 ETF histories from 2007-01-01 and checks BTC/USD separately, returning date bounds/counts without raw prices. The connected GitHub integration can inspect Actions and update repository files but does not expose workflow_dispatch; push-triggered runs intentionally skip authenticated steps and are not substitutes. Do not share the API key in chat. If the returned first valid dates do not support the agreed 2007-2008 window, preserve the per-symbol exceptions and then consider a separate controlled Twelve Data diagnostic on the non-EEM Master-20.

Files modified: .github/workflows/twelve-data-coverage.yml, docs/RECON20_R1_PROVIDER_SCREEN_2026-12-09.txt, README.md. No API request, raw market-data retrieval/storage, provider approval, backtest, universe/strategy change, dependency lockfile change, or Render configuration change occurred. **[PENDIENTE: manually dispatch the authorized Tiingo workflow and inspect authenticated per-symbol OHLC date bounds from 2007-01-01; then determine whether any targeted Twelve Data diagnostic is needed.]**


## RECON-20 R1 — user-launched Tiingo authenticated run — 2026-12-09

The user reports manually starting the authorized Tiingo workflow after the prior checkpoint. The run has not yet been inspected in this session, so no completion status, authentication outcome, symbol coverage, or history-depth result is inferred. The diagnostic is intended to request the 19 active ETFs from 2007-01-01 and assess BTC/USD separately.

The Twelve Data workflow's offline environment was corrected to install `pandas` alongside `pytest`. This addresses the earlier offline-test dependency failure only; it does not validate Twelve Data API authentication, historical coverage, duplicate integrity, corporate-action handling, or source eligibility. Twelve Data remains NOT APPROVED, and its known EEM conflicts remain a separate historical diagnostic finding; EEM is outside the active Master-20 panel.

Next action: inspect the terminal result of the user-launched Tiingo run, then decide whether a bounded Twelve Data non-EEM diagnostic is still useful. Do not infer provider approval or start a backtest from dependency installation or a successful workflow start alone.

No code, provider configuration, strategy, universe, data, dependencies, or Render configuration changed in this step. **[PENDIENTE: inspect the terminal authenticated Tiingo run and evaluate actual per-symbol coverage and data integrity.]**


## RECON-20 R1 — authenticated Tiingo coverage and BTC history follow-up — 2026-12-09

Inspected user-supplied authenticated Actions run [48349534993](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48349534993). The job completed successfully; 17/17 Tiingo offline tests passed; the repository Actions secret check passed and the masked TIINGO_API_KEY was injected. Current reference-price endpoint/timestamp checks passed for all 20 Master-20 instruments (19 ETFs + BTC/USD).

The same run requested history from 2007-01-01. All 19 ETFs returned valid OHLC rows through 2026-12-08. First dates were 2007-01-03 for most ETFs, with HYG 2007-04-11, EMB 2007-12-19 and BIL 2007-05-30. These bounds/counts are only preliminary diagnostics; the probe did not test complete exchange sessions, duplicates, split-adjusted OHLC, independent reconciliation or licensing eligibility. BTC/USD returned 3,277 daily rows from 2011-08-19 through 2020-09-09, so its history is stale and fails the intended current-coverage requirement. The original crypto request omitted endDate, although Tiingo's official Crypto Prices documentation supports explicit startDate and endDate.

Updated scripts/validate_tiingo_coverage.py to request BTC/USD daily history in non-overlapping calendar-year windows with explicit start/end dates and report only metadata: valid/unique date counts, duplicate/conflicting date groups, date bounds, number of windows and freshness status. Added offline tests in tests/test_tiingo_coverage.py for window boundaries and aggregation. Raw bars remain transient in memory and are never printed or persisted. These code changes are not yet validated by a completed post-change Actions run.

Next action: run the Tiingo workflow on main again and verify its offline tests plus the bounded BTC/USD history result. If BTC still ends in 2020 or has gaps/conflicting duplicate dates, keep it ineligible and assess an independently licensed crypto source. Complete the full R1 calendar, adjustment, split-event, metadata, licensing and independent OHLC reconciliation for ETFs before considering provider approval. Twelve Data remains NOT APPROVED; no backtest is authorized.

Files modified: scripts/validate_tiingo_coverage.py, tests/test_tiingo_coverage.py, docs/RECON20_R1_PROVIDER_SCREEN_2026-12-09.txt, and README.md. No raw data, credentials, provider payloads, private derived outputs, strategy definitions, universe, dependencies, or Render configuration were changed. **[PENDIENTE: validate updated annual BTC-history probe in Actions and complete R1 integrity/licensing gates; no backtest.]**


## RECON-20 R1 — Tiingo authenticated run rate-limit failure and retry correction — 2026-12-10

Inspected user-supplied Actions run [48355257851](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48355257851). The run checked out the prior probe commit, passed all 19 offline tests and the Actions secret check, then failed during the live API probe with HTTP 429 Too Many Requests. Only the first five ETF quote/history pairs completed; the remaining 14 ETFs and BTC/USD were rate-limited. The reported 5/20 current-price coverage is therefore an incomplete run, not a finding that the other symbols lack data. No artifact was uploaded, and the annual BTC history implementation was not validated.

The prior six-second pacing allowed up to ten requests/minute and had no retry handling. Updated the probe to use twelve-second minimum spacing and bounded retries for 429/5xx responses, honoring numeric Retry-After when present and otherwise applying increasing wait intervals. The retry delay itself satisfies the spacing rule, avoiding a redundant second wait. Added an offline regression test. These changes require a new Actions run before any coverage conclusion.

Files modified: `scripts/validate_tiingo_coverage.py`, `tests/test_tiingo_coverage.py`, `docs/RECON20_R1_PROVIDER_SCREEN_2026-12-09.txt`, and `README.md`. No raw market data, credentials, provider approval, backtest, dependency, strategy/universe or Render configuration change occurred. **[PENDIENTE: validate the rate-limit retry changes in Actions and complete R1 integrity/licensing gates; no backtest.]**


## RECON-20 R1 — Tiingo ETF history coverage validated preliminarily; BTC history remains blocked — 2026-12-10

Inspected authenticated Actions run [48471441302](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48471441302), executed on commit `e7b9c687abf907c639fde0b8f1a6f75cf43194ee`. The workflow completed; all 20 offline tests passed; the Actions secret check passed; and all 20 Master-20 instruments passed current reference-price endpoint/timestamp checks.

All 19 ETFs returned valid daily OHLC rows from their observed inception dates through 2026-12-09. Most start 2007-01-03; HYG starts 2007-04-11, EMB 2007-12-19 and BIL 2007-05-30. This is preliminary coverage evidence, not yet validation of complete exchange calendars, duplicate integrity, corporate actions/split-adjusted OHLC, independent reconciliation or licensing.

BTC/USD current reference-price metadata passed, but its daily-history query failed with HTTP 429 Too Many Requests. The workflow's 20/20 and `all_passed: true` metrics apply to current reference-price coverage, not historical eligibility. No artifact was uploaded and BTC historical bounds/counts remain unknown.

The conservative pacing/retry change has therefore enabled the full ETF panel and current quotes, but not BTC history. Next isolate BTC/USD history in a targeted diagnostic rather than repeating all ETF calls; use explicit bounded date windows, provider-compliant pacing and per-window metadata. If 429 persists, investigate crypto endpoint limits/entitlement and assess a separately licensed crypto source. Tiingo remains a candidate, not an approved provider; BTC history remains ineligible; no backtest is authorized.

Files modified: `docs/RECON20_R1_PROVIDER_SCREEN_2026-12-09.txt` and `README.md`. No raw market data, credentials, derived prices, code, dependencies, strategy/universe or Render configuration changed. **[PENDIENTE: isolate and validate BTC/USD daily history; complete ETF calendar, corporate-action, adjustment, licensing and independent reconciliation gates; no backtest.]**


## RECON-20 R1 — isolated BTC/USD diagnostic prepared — 2026-12-10

Added a manual Actions target selector to `.github/workflows/tiingo-coverage.yml`. The default `btc_only` path requests only BTC/USD daily history from 2011-01-01 and avoids repeating the 19 ETF requests; `master20` retains the full-panel diagnostic. Push-triggered executions remain offline-tests-only. The workflow and provider-screen documentation were updated (workflow commit `d7882701ef84afa369a9f7b8a033c5981bf74d9e`; provider-screen commit `38d4818c53316143ca5bbe63be68d525e53cb48e`).

The isolated authenticated run has not been launched because this GitHub connection does not expose workflow_dispatch. Next: open [Tiingo market-data coverage](https://github.com/asotomayorb/portfolio-strategy-lab/actions/workflows/tiingo-coverage.yml), select **Run workflow**, keep target `btc_only`, and inspect the resulting BTC history status and metadata. Do not treat current quote success as historical eligibility. If 429 persists, stop repeated requests and verify crypto endpoint quota/entitlement before considering another licensed source.

**[PENDIENTE: run and inspect the isolated BTC/USD history diagnostic; then complete ETF calendar, corporate-action, adjustment, licensing and independent reconciliation gates. No provider approval or backtest.]**


## RECON-20 R1 — BTC/USD historical endpoint passes preliminary coverage — 2026-12-10

Inspected authenticated Tiingo run [48532756540](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48532756540). It completed successfully on commit `125c7c0f17aac58e6f4d2011ff43b48f575944bb`; all 20 offline tests passed, the Actions secret check passed, and the isolated BTC/USD history step passed. The Master-20 step was correctly skipped.

BTC/USD history metadata: 5,556 valid daily OHLC rows across 5,556 unique dates, first date 2011-08-19, last date 2026-12-10, 16 annual windows, zero duplicate date groups, zero conflicting duplicate groups, and freshness pass. Pair metadata and current reference timestamp also passed. No raw prices were emitted or persisted and no artifact was uploaded. This resolves the prior BTC HTTP 429 blocker and confirms preliminary historical endpoint coverage; it is not yet proof of every expected daily session or full R1 data quality.

Remaining checks: quantify missing expected UTC daily dates; confirm the daily bar boundary and exchange aggregation methodology; independently reconcile BTC OHLC; verify licensing/retention terms; and complete ETF calendar, corporate-action and split-adjustment validation. BTC's first observed history date is 2011-08-19, not 2007; evaluate it against the actual BTC series inception. Tiingo remains a candidate, not an approved provider. **No backtest is authorized.**

Provider-screen documentation updated in commit `fc220535e0d193f08a7b1c27d4ffc7d14bbf17e0`. **[PENDIENTE: validate BTC expected daily-session gaps, UTC boundary, aggregation, independent OHLC reconciliation and licensing; complete ETF quality gates. No provider approval or backtest.]**


## RECON-20 R1 — BTC/USD preliminary coverage checkpoint fixed; UTC gap validator added — 2026-12-10

**User-approved Checkpoint:** freeze the preliminary BTC/USD historical endpoint result from Tiingo Actions run [48532756540](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48532756540): 5,556 valid daily OHLC rows across 5,556 unique dates, first observed date 2011-08-19, last date 2026-12-10, 16 non-overlapping annual request windows, zero duplicate/conflicting duplicate date groups, and freshness pass. The run passed 20/20 offline tests and the repository secret check. This is a historical endpoint-coverage checkpoint only; it does not approve Tiingo or establish full R1 eligibility. No raw bars/prices were emitted or persisted, and no artifact was uploaded.

Checkpoint boundaries: BTC is evaluated from its first observed history (2011-08-19), not the ETF 2007 start. The result does not yet establish every expected UTC calendar date, the provider's daily-bar boundary, venue aggregation methodology, OHLC correctness, independent reconciliation, licence/storage rights, or ETF calendar/corporate-action/split-adjustment quality. No backtest is authorized.

Follow-on implementation: scripts/validate_tiingo_coverage.py now normalizes timezone-aware BTC bar timestamps to UTC dates and compares observed dates with every calendar day between the first and last observed dates. It reports expected/missing daily-date counts, compact missing-date ranges and a completeness flag; a series with gaps is labelled available_with_missing_utc_days rather than a clean available. Added synthetic offline tests in tests/test_tiingo_coverage.py for gap-range aggregation and end-to-end diagnostic reporting. This date-gap check does not infer or certify the provider's daily-bar boundary or aggregation source.

Files modified: scripts/validate_tiingo_coverage.py, tests/test_tiingo_coverage.py, and README.md. Script commit: 2ae68cf832ccbdd09dc0709ae70fe9b7d3171658; test commit: 8775e631305ce11760227551d2736009e0d51675. The GitHub connection exposed no workflow-dispatch operation, and no push-triggered run was returned for the test commit; therefore the new tests are not yet CI-validated. No provider API request, raw market-data retrieval/storage, strategy/universe change, dependency change, or Render configuration change occurred.

**[PENDIENTE: execute and inspect the offline CI suite for the UTC-gap implementation; then inspect BTC missing-date output, confirm Tiingo's daily-bar boundary and venue aggregation from authoritative provider documentation, independently reconcile BTC OHLC and licensing/retention; complete ETF exchange-calendar, corporate-action/split-adjustment, independent-reconciliation and licensing gates. Tiingo remains a candidate, not approved. No backtest.]**


## RECON-20 R1 — BTC UTC-gap quality gate strengthened; offline CI passed — 2026-12-10

The user-approved preliminary BTC/USD endpoint-coverage checkpoint above remains fixed and unchanged. Follow-on code now separates current-quote coverage from historical-series quality: BTC history is classified as cleanly available only when the observed UTC-date span has no missing calendar dates, no duplicate date groups, and passes freshness. Missing-day, duplicate-date, stale and no-history outcomes receive distinct status labels, and a separate history_quality_pass flag is emitted. Added offline tests for complete, gapped, duplicated, stale and empty BTC histories.

Validation: Tiingo coverage Actions run [48564303792](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48564303792), on test commit dcf7af67a309df91b5fbbed476656bc1febd98d4, completed successfully. The workflow ran 23 tests; all 23 passed in 0.05 seconds. It was a push-triggered offline test run: the secret check and both live-data steps were skipped, so it did not query Tiingo or validate actual BTC missing-date output.

Official methodology review: Tiingo's Crypto API documentation states that users can select exchanges and that aggregate OHLCV is compiled on-the-fly; it also documents timestamps as dependent on resampleFreq. The public documentation reviewed does not define the precise 1day UTC boundary or which exchanges are included by default when exchanges is omitted. The docs also describe optional exchangeData and separately warn about inconsistencies in crypto feeds in the context of the deprecated Top-of-Book endpoint. The current probe uses Crypto Prices, not Top-of-Book. See section 20 of docs/RECON20_R1_PROVIDER_SCREEN_2026-12-09.txt. Source: https://www.tiingo.com/documentation/crypto

Additional workflow side effect: the same push also started unrelated legacy Phase 1 Actions workflows. The Phase 1 history-comparison, external-universe and reserved-holdout jobs completed successfully; the broad Phase 1 test/robustness workflow was still running when this note was recorded. These workflows are not RECON-20 validation and do not authorize reopening or changing frozen Phase 1 definitions. No result from them is used as evidence for Master-20 provider eligibility.

Files modified in this continuation: scripts/validate_tiingo_coverage.py, tests/test_tiingo_coverage.py, docs/RECON20_R1_PROVIDER_SCREEN_2026-12-09.txt, and README.md. The UTC date-gap and history-quality implementation is now CI-validated offline. No live BTC request, raw market-data retrieval/storage, strategy/universe change, dependency change, or Render configuration change occurred.

**[PENDIENTE: run the authenticated BTC-only diagnostic to inspect missing UTC dates; obtain written/authoritative confirmation of the 1day timestamp boundary, default/effective historical exchange set and exchangeData coverage; independently reconcile BTC OHLC; complete licence/retention and ETF calendar/corporate-action/split-adjustment/reconciliation gates. Tiingo remains a candidate, not approved. No RECON-20 backtest.]**


## RECON-20 R1 — BTC UTC quality checkpoint and repository audit — 2026-12-10

**User-approved Checkpoint:** freeze the UTC-gap validator implementation and its offline CI validation. The implementation in `scripts/validate_tiingo_coverage.py` and regression suite in `tests/test_tiingo_coverage.py` passed 23/23 tests in Tiingo Actions run [48564303792](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48564303792), commit `dcf7af67a309df91b5fbbed476656bc1febd98d4`. This checkpoint covers code behavior on synthetic/offline cases only; it does not certify live BTC calendar completeness, approve Tiingo, or authorize a backtest.

**Authenticated follow-up:** user-launched BTC-only run [48566248244](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48566248244) completed successfully on commit `4984891db3769b68c080ccbf662f9a9fcd821899`. The 23 tests passed again, the secret check passed, and the BTC history request completed; the Master-20 request was skipped. Metadata: 5,556 valid/unique daily rows, 2011-08-19 through 2026-12-10, 5,593 expected calendar dates, 37 missing UTC dates in 23 ranges, zero duplicate groups and zero conflicting duplicate groups, freshness pass. The resulting history status is `available_with_missing_utc_days`; `history_quality_pass=false`. The top-level `all_passed`/coverage result describes current reference-price coverage and must not be interpreted as historical completeness.

Missing UTC ranges and interpretation are recorded in section 21 of `docs/RECON20_R1_PROVIDER_SCREEN_2026-12-09.txt`. These dates are not yet classified as genuine provider omissions: Tiingo's exact daily-bar boundary, timezone/date-label convention and historical venue aggregation/default exchange set remain unconfirmed. Do not fill, interpolate, forward-fill or relax the gap gate. Independently reconcile the dates using a licensed source with matching conventions. Tiingo remains a candidate, not approved; no RECON-20 backtest is authorized.

**Repository process/documentation audit:** reviewed the README, research map, provider/universe drafts, workflow inventory and relevant validation scripts/tests. Added explicit historical/superseded banners to:
- `docs/MARKET_DATA_PROVIDER_EVALUATION_2026-11-09.txt` — earlier 13-instrument application/provider scope.
- `docs/EODHD_PROVIDER_EVALUATION_2026-11-11.txt` — EODHD candidate assessment; not an approval.
- `docs/FREE_PROVIDER_STRATEGY_2026-12-09.txt` — preliminary Twelve Data-first draft superseded by authenticated findings.
- `docs/CROSS_ASSET_UNIVERSE_PROVIDER_COVERAGE_2026-12-09.txt` — historical EEM-based provider snapshot.
- `docs/RESEARCH_UNIVERSE_PROPOSAL_2026-12-09.txt` — EEM proposal superseded by frozen VWO Master-20.
- `docs/PROTOCOL.md` — legacy Phase 1 ticker list only.
- `docs/DATA_QUALITY_V1.md` — historical local-workbook audit, not current provider evidence.

Updated `docs/README_RESEARCH_MAP.txt` with the authoritative current RECON-20 state, document routing, frozen universe and explicit exclusions. Historical protocols, run records and rejected-provider evidence were retained rather than deleted: they are required to prevent discarded choices from being reintroduced. No current executable source, test, protocol or historical result was removed. No strategy, universe, data, dependency, credential, provider approval or Render configuration was changed.

Files modified in this step: `docs/MARKET_DATA_PROVIDER_EVALUATION_2026-11-09.txt`, `docs/EODHD_PROVIDER_EVALUATION_2026-11-11.txt`, `docs/FREE_PROVIDER_STRATEGY_2026-12-09.txt`, `docs/CROSS_ASSET_UNIVERSE_PROVIDER_COVERAGE_2026-12-09.txt`, `docs/RESEARCH_UNIVERSE_PROPOSAL_2026-12-09.txt`, `docs/PROTOCOL.md`, `docs/DATA_QUALITY_V1.md`, `docs/README_RESEARCH_MAP.txt`, `docs/RECON20_R1_PROVIDER_SCREEN_2026-12-09.txt`, and `README.md`.

**[PENDIENTE: obtain authoritative Tiingo confirmation of 1day boundary/timezone and historical exchange aggregation/defaults; independently reconcile the 37 BTC UTC-date gaps; complete BTC/ETF OHLC, ETF calendar, corporate-action/split-adjustment and licensing/retention gates. Tiingo remains a candidate, not approved. No RECON-20 backtest.]**


## RECON-20 R1 — BTC reconciliation research and workflow safety — 2026-12-10

Authenticated BTC-only diagnostic [48566248244](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48566248244) established 37 missing UTC calendar dates across 23 ranges in the 5,556-date series. This remains a failed historical-quality gate, not a confirmed provider omission; Tiingo's 1day boundary, date label and historical default exchange set are still undocumented publicly.

Independent-source research:
- CoinAPI is a potential exchange-specific reconciliation source (not approved): its official FAQ documents UTC processing and UTC-midnight 1DAY boundaries, but OHLCV/trades are per exchange and not aggregated. Its standardized bars are derived from trade streams; no bar is emitted when no trades occurred. Historical venue coverage, cost and licence/retention rights remain unverified.
- Coin Metrics is a secondary candidate (not approved): its market candles are trade-derived and market-specific, but it explicitly forward-fills candles with zero volume when no trades occur. Candle-row presence alone therefore cannot establish trade/calendar completeness.
- Vendor findings, limits and required checks are recorded in section 22 of docs/RECON20_R1_PROVIDER_SCREEN_2026-12-09.txt. No new provider account, API key, plan or API request was used.

**Workflow audit and correction:** pushes to README/docs had been triggering historical Phase 1 robustness, history comparison, external-universe and reserved-holdout workflows. This was unnecessary and risked producing new legacy reports during RECON-20. Corrected:
- .github/workflows/ci.yml now runs unit tests only; it no longer launches historical robustness/backtest scripts.
- .github/workflows/external-validation.yml, history-comparison.yml, reserved-holdout.yml, all remaining Phase 1/Phase 2 research workflows, and both EODHD workflows are manual-dispatch only.
- Tiingo and Twelve Data push path filters no longer include README or provider draft documents; push runs remain offline tests only, while authenticated queries require manual dispatch.
- No strategy, universe, historical result, data file, provider approval, dependency or Render setting was changed.

The earlier documentation commit triggered legacy Phase 1 workflows and offline provider tests. Those legacy jobs completed successfully, but they are not RECON-20 evidence. The Twelve Data authenticated job was skipped. The generic test/analysis workflow that ran on the earlier commit completed its historical strategy robustness steps; those outputs are not adopted or used to reopen frozen Phase 1 definitions.

Validation: unit-only CI completed successfully on commit 567450ec012b59d19d2c7617043fe266c85aa7eb in run [48573173440](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48573173440): 88 tests passed in 99.27 seconds. Tiingo offline tests passed in [48573053455](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48573053455); Twelve Data offline tests passed in [48573053450](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48573053450), with its authenticated job skipped. After converting all remaining legacy Phase 1/2 and EODHD workflows to manual-only, unit-only CI runs [48573418165](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48573418165) and [48573500042](https://github.com/asotomayorb/portfolio-strategy-lab/actions/runs/48573500042) were still in progress when this record was written; their final conclusions must be checked before claiming those latest workflow edits are fully CI-validated.

Files changed in this continuation: .github/workflows/ci.yml, .github/workflows/external-validation.yml, .github/workflows/history-comparison.yml, .github/workflows/reserved-holdout.yml, .github/workflows/eodhd-coverage.yml, .github/workflows/eodhd-split-adjustment.yml, .github/workflows/phase1-statistical-uncertainty.yml, .github/workflows/phase1b.yml, .github/workflows/phase2a.yml, .github/workflows/phase2c.yml, .github/workflows/phase2d.yml, .github/workflows/phase2e.yml, .github/workflows/phase2f_rebalance.yml, .github/workflows/phase2g_first_year_only.yml, .github/workflows/phase2h_lump_sum.yml, .github/workflows/tiingo-coverage.yml, .github/workflows/twelve-data-coverage.yml, docs/README_RESEARCH_MAP.txt, docs/RECON20_R1_PROVIDER_SCREEN_2026-12-09.txt, and README.md.

**[PENDIENTE: obtain Tiingo's written 1day boundary and historical venue-set methodology; if available, inspect historical exchangeData metadata without emitting/storing prices; independently reconcile the 37 BTC date gaps against matching UTC per-venue data and verified licence terms; complete ETF calendars, corporate actions/split adjustment, OHLC reconciliation and licensing. Tiingo and alternate providers remain unapproved. No RECON-20 backtest.]**


## Twelve Data Basic reassessment — research-only candidate — 2026-12-10

The active RECON-20 phase is research-only: provider eligibility, coverage, methodology and data-quality investigation, not strategy backtesting or investment-performance analysis. Twelve Data Basic is a genuine $0 plan with 8 API credits/minute and 800/day; its current public plan matrix lists ETF and cryptocurrency market data, and official guidance advertises daily historical OHLC for most symbols from first trading date, with a 5,000-row request cap. US historical/EOD data is described as all-exchange aggregated and available on Basic. Daily OHLC is documented as split-adjusted, but Basic does not include the Dividends or Splits endpoints, so total-return adjustment and event-level verification are not established.

The Terms permit internal processing/storage in principle but limit retention to the subscription-permitted duration and require deletion within 30 days after termination. Written clarification is required on individual personal-research eligibility and persistent local retention under Basic before any API request. EEM remains quarantined because the prior diagnostic found 604 duplicate-date groups with conflicting OHLC. No Twelve Data API request, new data retrieval, account creation, payment, code change, workflow dispatch or backtest was made. See provider-screen section 29 and the current research map.

**[PENDIENTE: obtain Twelve Data Basic licence/retention/symbol-coverage clarifications; if cleared, perform bounded non-EEM research-only metadata and quality diagnostics. No strategy backtest.]**


## RECON-20 R1 — additional zero-cost source screen — 2026-12-10

Public-document research only; no market-data API, free catalogue, or preview request was made.

- **Market History:** conditional partial candidate. Its published free account allowance is 250,000 bars/month for 1h and longer timeframes; its terms allow internal research/storage and state that the data licence survives plan end. The US stocks dataset includes ETFs from the consolidated tape and publishes corporate actions, with split/all adjustments available on query. However, the documented crypto spot universe is Binance BTCUSDT, not the frozen BTC/USD pair, and daily ETF history/first dates need per-symbol verification. Never buy bars, subscribe, or follow any 402/pay-per-request path. Only a strict free-only capped diagnostic could be considered after source approval.
- **StashGamma:** ETF-only lead. It advertises no-card/no-trial free daily US stock/ETF OHLCV and up to 20 years, but no crypto, no dividend adjustment and no point-in-time history. Its public pages reviewed do not establish sufficiently clear controlling licence/retention rights; no account or API request.
- **Twelve Data Basic:** remains conditional. In addition to individual-use and retention questions, the official crypto exchange page labels BTC/USD a “Trial symbol”; Basic crypto availability does not by itself prove this exact pair is included in the permanent free tier. Written confirmation is required.
- **Decision:** no new provider is approved. Market History cannot satisfy Master-20 alone; StashGamma cannot satisfy BTC/USD; Twelve Data remains the only candidate advertised for the complete asset classes but has unresolved rights and symbol entitlement. EEM remains quarantined. No data retrieval, reconciliation, ingestion, backtest or investment conclusion is authorized.
- Full findings: [zero-cost source reassessment](docs/RECON20_R1_ZERO_COST_SOURCE_REASSESSMENT_2026-12-10.txt).

**[PENDIENTE: verify Twelve Data Basic individual-use/persistent-retention rights and exact BTC/USD entitlement in writing; verify Market History per-symbol daily ETF coverage and free-quota sufficiency without making paid requests; resolve StashGamma licence/retention before reconsideration. No provider approved; no API/catalogue requests or data retrieval authorized.]**
