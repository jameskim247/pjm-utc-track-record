# CurrentIQ | PJM Up-to-Congestion Trading

Jan 1, 2023 to Dec 16, 2026 · 1,446 daily observations  
Simulated net P&L in USD includes provisional estimates.

**Provisional net P&L within 2026-11-01 through 2026-12-16.** Historical UTC estimates use charges available at the December 15, 2026 review. Pending charges use prior published rates. The latest reserve date used for these estimates is 2026-12-13. Dates before December 15, 2026 are retrospective simulations. Subsequent dates are paper results. Estimates affect totals, Sharpe and drawdowns.

In the CSV files, `provisional` flags estimates and `partial_provisional` also flags missing days. Reported day counts include estimates.

[Investor brief (PDF)](data/docs/currentiq-pjm-utc-investor-brief.pdf) · [Investor overview](data/docs/pjm-utc-investor-overview.md)

| Cumulative P&L | Annualized Sharpe | Maximum drawdown | Worst day |
|---:|---:|---:|---:|
| **$6,273,539** | **3.327** | **-$213,302** | **-$112,737** |

![Cumulative P&L and drawdown](data/docs/assets/performance.svg)

## Annual results

| Year | P&L | Maximum drawdown | Worst day | Required capital | ROC |
|---|---:|---:|---:|---:|---:|
| 2023 | $781,203 | -$204,896 | -$112,737 | Pending | Pending |
| 2024 | $1,000,795 | -$213,302 | -$80,007 | Pending | Pending |
| 2025 | $2,776,877 | -$121,268 | -$90,463 | Pending | Pending |
| 2026 | $1,714,664 | -$99,778 | -$81,742 | Pending | Pending |

## Coverage

Blank amounts are pending and excluded from totals. A zero is a reported result. Each period shows reported days and calendar days within the dates shown. Partial periods include only reported days.

Required capital covers operating needs plus twice maximum drawdown. ROC includes 4% annual interest on available cash. Trading P&L excludes interest.

Simulated fills exclude own-price impact. Executable depth remains unverified. Path congestion and simultaneous awards can limit actual execution.

## Risk

Market prices, liquidity and execution costs can change results. Losses can exceed the drawdown shown.

Nov 1 to Dec 16, 2026 includes provisional net estimates. Verified charges will replace estimates. Sharpe uses daily P&L and sample volatility, annualized by √365. Annual drawdowns reset each January.

## Data

[Daily](data/core/daily.csv) · [Weekly](data/core/weekly.csv) · [Monthly](data/core/monthly.csv) · [Annual](data/core/summary.csv)
