# CurrentIQ · PJM Up-to-Congestion Trading

Up-to-congestion bids trade a change in the price difference between two PJM settlement points.

**Simulated results · January 1, 2023 – November 30, 2026 · 1,430 days**  
After modeled price impact and settlement charges. The strategies were developed and ranked with knowledge of this history.

[One-page brief](investor-brief.pdf) · [Daily records and CSV guide](data/README.md) · [Methodology](methodology.md) · [All markets](https://github.com/jameskim247/currentiq-power-trading)

## Results

| Choice | P&L / year | Sharpe | ROC | Max drawdown | Worst day | Positive months |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **[Balanced](data/strategies/balanced/daily.csv)** | $1.08M | 3.28 | 76.7% | -14.5% | -$125K | 41 / 47 |
| **[Short](data/strategies/short/daily.csv)** | $1.17M | 3.01 | 79.7% | -15.9% | -$134K | 41 / 47 |
| [Long](data/strategies/long/daily.csv) | $893K | 2.43 | 56.3% | -18.5% | -$145K | 35 / 47 |

P&L, Sharpe and return on capital (ROC) are annualized. Drawdown is measured against modeled funding. The first two rows lead the full-period ranking.

![Cumulative simulated trading P&L and drawdown for Balanced and Short](assets/performance.png)

## Trading P&L by year

| Choice | 2023 | 2024 | 2025 | 2026 to Nov 30 | Total |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Balanced | $1,123,685 | $975,862 | $1,089,141 | $1,041,655 | $4,230,343 |
| Short | $855,807 | $1,166,925 | $1,372,719 | $1,174,666 | $4,570,119 |
| Long | $1,206,656 | $871,839 | $786,428 | $635,224 | $3,500,147 |

Dollar results cover only the dates shown. Individual years are not annualized. Availability of similar paths does not establish how much volume would clear on a given constraint.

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
