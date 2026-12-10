# Provider licensing clarification requests — 2026-12-10

Status: **DRAFT ONLY — not sent.** No provider contact, account creation, API key, subscription, purchase or data request has been made.

Purpose: obtain written permission and operational details before any new market-data retrieval for the private RECON-20 research process. Do not attach vendor data, API keys, credentials, raw prices or private workflow logs.

## 1. CoinAPI — priority technical candidate

Official legal references:
- Customer Agreement / AUP: https://www.coinapi.io/legal
- Usage Policy: https://www.coinapi.io/usage-policy
- Market Data API pricing: https://www.coinapi.io/products/market-data-api/pricing
- Historical OHLCV FAQ: https://www.coinapi.io/products/market-data-api/faq

Suggested subject: **Licence clarification — individual private quantitative research and historical BTC/USD data**

Suggested message:

Hello CoinAPI team,

I am evaluating the Market Data API for a private, non-customer-facing investment research project. The work is conducted by an individual for personal portfolio research and may include historical OHLCV quality checks, cross-provider data validation and backtesting. No market data would be redistributed or exposed through a public API or customer-facing product.

Before creating an account or using the API, could you please confirm in writing:

1. Does the Customer Agreement's grant for "internal business purposes only" cover an individual natural person using the data solely for personal portfolio research and private backtesting, without operating a company?
2. May historical OHLCV and trade data retrieved under the applicable plan be stored persistently in a private local research database and private GitHub repository? What storage, backup, retention and deletion obligations apply during the subscription and after cancellation/downgrade/termination?
3. May I retain non-reconstructable derived outputs such as data-quality flags, aggregate statistics, test metrics and backtest results? Are there thresholds or restrictions on derived data that must be removed?
4. Does the licence permit using the data in a private AI-assisted research workflow, including sending limited data or derived outputs to an AI service, and what specific no-training / retention / approved-provider conditions apply?
5. For each underlying exchange/market, does CoinAPI have the rights necessary to license historical BTC/USD OHLCV and trade data to an individual customer in Chile for this use?
6. Which exact BTC/USD spot symbol IDs have historical OHLCV and trades, and what are their earliest available dates? Can you provide the coverage dates for each venue without returning price data?
7. For 1DAY OHLCV, please confirm the precise UTC interval boundary, timestamp-label convention, and whether the bar is built using exchange event time or CoinAPI reception time.
8. The historical OHLCV documentation says nearest available bars on the same UTC date may be returned when a requested window has no trades, while the FAQ says no-trade intervals have no OHLC values and can be represented with `include_empty_items`. Please explain exactly how a client can distinguish a true bar for the requested interval from a nearby bar returned for the same UTC date.
9. What is the exact credit calculation for one BTC/USD daily history request over a specified date range, including metadata requests, pagination, empty intervals and minimum request charges? Can a hard account spending cap be configured so no automatic recharge or overage occurs?
10. Can you confirm that the above permissions apply to a private research repository whose source code may be public but whose data, credentials and results are kept private?

Please point me to the controlling contractual clauses or provide an addendum if any of these uses require a different licence.

Thank you.

## 2. Tiingo — written clarification required before any further use

Official Terms: https://app.tiingo.com/tos/

Suggested subject: **Clarification of Crypto API terms for private BTC/USD data-quality research**

Ask Tiingo to confirm:

1. Which plan is currently attached to the user's account and which version/date of the Terms governs it?
2. Does the prohibition on using Tiingo Data to "validate, reconcile, or confirm another dataset" also prohibit using an independent dataset to validate Tiingo's own BTC/USD data quality, without using Tiingo to validate the independent source?
3. Is any one-way comparison or reconciliation workflow permitted under the current plan? If so, define the permitted direction, operations, outputs and storage.
4. May metadata-only outputs (date counts, missing-date flags, duplicate counts, quality status) be stored in a private GitHub repository or Actions logs? For how long and under which plan?
5. Which exact exchanges are included by default in the BTC/USD aggregate for each historical date, and can Tiingo provide an effective-dated exchange-membership record?
6. What exact UTC boundary, timestamp label and interval-closure convention apply to `resampleFreq=1day`?
7. Is `exchangeData` available for the required historical range and does it include enough metadata to identify missing/zero-trade venue-days without exposing or retaining raw prices?
8. Does the current plan permit the intended private strategy research/backtesting?
9. Is query-based use through ChatGPT/OpenAI permitted under the Approved Inference Provider conditions for the user's exact plan and settings?

Do not send Tiingo data, price payloads, API keys or credentials with the request.

## 3. Coin Metrics — community coverage / non-AI terms clarification

Official references:
- Master Terms: https://coinmetrics.io/wp-content/uploads/2025/01/Master-Terms-Jan-6-2025.pdf
- Community Data: https://github.com/coinmetrics/product-docs/blob/master/docs/packages/coin-metrics-community-data.md
- API access: https://github.com/coinmetrics/product-docs/blob/master/docs/access-our-data/api/README.md

Ask Coin Metrics:

1. Is the January 6, 2025 Master Terms PDF still the current controlling version, and can an individual obtain a plan for private personal investment research?
2. Which BTC/USD market-candles and historical market-trades endpoints, venues and date ranges are available under Community Data specifically? Please distinguish Community from Pro coverage.
3. Does Community Data include historical BTC trade counts or actual trades for Bitstamp, Bitfinex, Kraken, Mt.Gox and other relevant early venues, or are these Pro-only?
4. What is the applicable Creative Commons licence version and are private research, persistent local storage and non-commercial derived statistics permitted?
5. Please confirm whether the AI System prohibition in section 5.2(ix) applies only to Professional/contracted services or also to Community endpoints. Until confirmed otherwise, do not send Pro data or its derivatives to an AI system.
6. For Pro, what storage and deletion rights apply after Order Form expiration, and can any derived data/backtest outputs be retained?

## 4. Decision rule

Do not create an account, provide payment details, obtain API keys, query data, store data or run a reconciliation/backtest until the provider has answered the relevant questions in writing and the exact plan/order terms have been reviewed.

A public marketing page, free-credit offer, API key, successful HTTP response or generic statement that "quantitative research is supported" is not a substitute for a licence covering this individual user's exact use.

**Current decision:** Tiingo PAUSED; CoinAPI leading technical candidate but NOT APPROVED; Coin Metrics Pro NOT APPROVED for AI-assisted processing; Coin Metrics Community UNVERIFIED. No provider is approved and BTC remains quality-blocked.
