# CurrentIQ | PJM Up-to-Congestion Trading

**Systematic electricity-market trading research for capital and execution partners.**

CurrentIQ develops proprietary research and proposed daily portfolios for PJM Up-to-Congestion (UTC) trading. We are seeking a partner with qualified PJM market access, execution capacity, collateral and an agreed risk mandate.

**[Read the investor brief (PDF)](data/docs/currentiq-pjm-utc-investor-brief.pdf)** · **[Explore the detailed overview](data/docs/pjm-utc-investor-overview.md)**

## Historical paper results

January 1, 2021–September 30, 2026 · 2,099 calendar days · $5 million simulated account

| Portfolio | Modeled net P&L | Maximum modeled drawdown |
|---|---:|---:|
| **Buffer, including initialization** | **$7,716,959** | **$244,573** |

Buffer pricing began July 1, 2021. The preceding six months earned $270,232 under inherited pricing. The remaining 1,918 days contributed $7,446,727 with Buffer pricing active.

**Execution capacity remains unverified.** Limiting each ticket to 10 MW reduced annualized modeled net from $1,342,839 to $804,374 at unchanged clearing prices. The 50 best days supplied 64.85% of total net.

**Basis.** Hypothetical historical research with no executed trades. The replay assumes price-taking awards and half fills on ties. Net cash deducts modeled reserve, administration, execution, ticket and fixed charges. Financing, actual market impact and participant-specific adjustments remain unresolved. Repeated strategy selection used this history. No independent test remains within it.

### Annualized daily P&L Sharpe

**3.173** across the full replay and **3.255** during active pricing. Published Sharpe uses mean daily net dollars divided by sample standard deviation, multiplied by √365 with a zero benchmark. The research convention uses √365.25 and gives 3.174 for the full replay. Annualized dollars use 365.25 days.

### Annual results

| Period | Modeled net P&L |
|---|---:|
| 2021 | $617,962 |
| 2022 | $1,437,720 |
| 2023 | $781,203 |
| 2024 | $1,000,795 |
| 2025 | $2,776,877 |
| 2026 through September 30 | $1,102,402 |
| **Total** | **$7,716,959** |

Totals use unrounded daily amounts. The simulated universe expanded to 47 locations. All 2,162 eligible directions were submitted in each applicable full-universe cycle, and 2,075 received simulated awards at least once.

### Forward paper record

**Buffer-F1** is registered from December 15, 2026. The [separate daily record](data/core/forward.csv) lists timestamped decisions, misses and settlement status. [Forward methodology](data/docs/forward.md) explains the provisional signal fallback and [registration](proof/core/commitments/registration.json). The historical figures above exclude every forward date.

## Data and verification

**Daily market updates** · The [forward CSV](data/core/forward.csv) records the decision first. Starting at 1:31 pm Eastern on the preceding day, the publisher checks for complete PJM day-ahead prices and reports simulated cleared MWh. After delivery it checks for complete official hourly real-time prices and reports the first modeled gross P&L before fees. Checks repeat daily, including weekends. Blank fields mean unavailable or pending. DA and RT timestamps are capture times. The first gross mark stays fixed. Settlement columns report the latest cost-adjusted calculation and revisions separately. These are paper results.

[Daily](data/core/daily.csv) · [Weekly](data/core/weekly.csv) · [Monthly](data/core/monthly.csv) · [Annual](data/core/summary.csv) · [Reconciliation](data/core/reconciliation.csv) · [Coverage](data/core/coverage.csv) · [Status](data/core/publication.json)

[Risk and stress tests](data/risk/stress.md) · [Fees](data/docs/fees.md) · [Submission and credit](data/docs/submission-credit.md) · [Evidence](data/docs/evidence.md) · [File hashes](proof/records.sha256)

Run `python3 scripts/verify.py` from the repository root to check aggregate receipts, calculations, document bindings and file integrity. Historical hashes cannot establish when a decision was made. Order details remain private.

## Explore a partnership

Begin with a technical review of a routine day and a loss day. Reconcile modeled awards and charges, assess feasible size and credit, then agree on limits for a prospective evaluation.

**James Kim, PhD · CurrentIQ LLC · [james@currentiq.app](mailto:james@currentiq.app)** · [currentiq.app](https://currentiq.app)
