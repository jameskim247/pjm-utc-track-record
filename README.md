# CurrentIQ | PJM Up-to-Congestion Trading

Jan 1, 2023 to Dec 23, 2026 · 1,453 daily observations

Simulated P&L in USD. Includes estimates pending ISO updates. See daily records.

[Investor brief (PDF)](data/docs/currentiq-pjm-utc-investor-brief.pdf) · [Investor overview](data/docs/pjm-utc-investor-overview.md)

| Cumulative P&L | Annualized Sharpe | Maximum drawdown | Worst day |
|---:|---:|---:|---:|
| **$6,385,259** | **3.368** | **-$211,818** | **-$112,129** |

![Cumulative P&L and drawdown](data/docs/assets/performance.svg)

## Annual results

| Year | P&L | Sharpe | Max drawdown | Worst day | Required capital | ROC |
|---|---:|---:|---:|---:|---:|---:|
| 2023 | $823,322.55 | 2.668 | -$201,315 | -$112,129 | $618,744.62 | 138.80% |
| 2024 | $1,037,472.13 | 2.976 | -$211,818 | -$79,368 | $578,058.88 | 185.73% |
| 2025 | $2,817,130.12 | 4.824 | -$118,942 | -$89,911 | $361,919.84 | 794.21% |
| 2026 YTD | $1,707,334.39 | 2.957 | -$98,710 | -$81,598 | $1,620,331.71 | 110.47% |

Capital includes operating cash and a risk reserve. ROC includes 4% annual interest on available cash.

Sharpe uses daily P&L and sample volatility, annualized by √365. Annual drawdowns reset each January.

## Data

[Daily](data/core/daily.csv) · [Weekly](data/core/weekly.csv) · [Monthly](data/core/monthly.csv) · [Annual](data/core/summary.csv) · [Capital and ROC](data/core/capital.csv) · [Performance](data/core/performance.csv)

Retrospective simulations for missed submissions on 2026-12-19. Estimated results update with official prices and charges.
