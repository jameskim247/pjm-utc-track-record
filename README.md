# CurrentIQ · PJM Up-to-Congestion Trading

Up-to-congestion bids trade a change in the price difference between two PJM settlement points.

**Simulated results · January 1, 2023 – December 24, 2026 · 1,454 days**  
After modeled price impact and settlement charges. The strategies were developed and ranked with knowledge of this history.

Recent results include estimates. [Dates and basis](methodology.md#recent-results)

[One-page brief](investor-brief.pdf) · [Daily records and CSV guide](data/README.md) · [Methodology](methodology.md) · [All markets](https://github.com/jameskim247/currentiq-power-trading)

## Results

| Choice | P&L / year | Sharpe | ROC | Max drawdown | Worst day | Positive months |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **[Balanced](data/strategies/balanced/daily.csv)** | $1.07M | 3.28 | 76.3% | -14.5% | -$125K | 42 / 48 |
| **[Short](data/strategies/short/daily.csv)** | $1.16M | 3.02 | 79.3% | -15.9% | -$134K | 42 / 48 |
| [Long](data/strategies/long/daily.csv) | $888K | 2.43 | 56.0% | -18.5% | -$145K | 36 / 48 |

P&L, Sharpe and return on capital (ROC) are annualized. Drawdown is measured against modeled funding. The first two rows led the ranking at the original selection date.

![Cumulative simulated trading P&L and drawdown for Balanced and Short](assets/performance.png)

## Trading P&L by year

| Choice | 2023 | 2024 | 2025 | 2026 to Dec 24 | Total |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Balanced | $1,123,685 | $975,862 | $1,089,141 | $1,088,564 | $4,277,252 |
| Short | $855,807 | $1,166,925 | $1,372,719 | $1,232,365 | $4,627,817 |
| Long | $1,206,656 | $871,839 | $786,428 | $673,586 | $3,538,510 |

Dollar results cover only the dates shown. Individual years are not annualized.

## Daily P&L correlation

| Strategy | Balanced | Long | Short |
| :--- | ---: | ---: | ---: |
| Balanced | — | +0.85 | +0.94 |
| Long | +0.85 | — | +0.74 |
| Short | +0.94 | +0.74 | — |

The alternatives share market exposure. Combining them would require a separate auction and funding analysis. Low average correlation can coexist with large losses on the same day.

## Hosting a strategy or portfolio

[Contact James Kim, PhD](mailto:info@currentiq.app) to evaluate a complete strategy or portfolio at your desk’s proposed size. A smaller pilot requires its own execution and funding review.

Historical simulations do not establish achievable fills or future returns. [CurrentIQ](https://currentiq.app/)

[Daily commitments](commitments.csv) link simulated results to decisions recorded before the bidding cutoff. [How to verify](data/README.md#decision-verification)
