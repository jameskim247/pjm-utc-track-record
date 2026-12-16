# CurrentIQ | PJM Up-to-Congestion Trading

Jan 1, 2023 to Dec 14, 2026 · 1,444 daily observations  
Simulated net P&L in USD includes provisional estimates.

**Provisional net P&L for 2026-11-01 through 2026-12-14.** These historical simulations use estimated charges as of December 15, 2026. December uses November administrative rates. December 9–14 uses December 8 reserve rates. Affected totals, Sharpe and drawdowns include these estimates. We will revise them when PJM charges are verified.

In the CSV files, `provisional` flags estimates and `partial_provisional` also flags missing days. Reported day counts include estimates.

[Investor brief (PDF)](data/docs/currentiq-pjm-utc-investor-brief.pdf) · [Investor overview](data/docs/pjm-utc-investor-overview.md)

| Cumulative P&L | Annualized Sharpe | Maximum drawdown | Worst day |
|---:|---:|---:|---:|
| **$6,262,744** | **3.324** | **-$213,302** | **-$112,737** |

![Cumulative P&L and drawdown](data/docs/assets/performance.svg)

## Annual results

| Year | P&L | Maximum drawdown | Worst day |
|---|---:|---:|---:|
| 2023 | $781,203 | -$204,896 | -$112,737 |
| 2024 | $1,000,795 | -$213,302 | -$80,007 |
| 2025 | $2,776,877 | -$121,268 | -$90,463 |
| 2026 | $1,703,869 | -$99,778 | -$81,742 |

## Coverage

Blank amounts are pending and excluded from totals. A zero is a reported result. Each period shows reported days and calendar days within the dates shown. Partial periods include only reported days.

## Risk

Market prices, liquidity and execution costs can change results. Losses can exceed the drawdown shown.

Nov 1 to Dec 14, 2026 is provisional. Charges estimated as of Dec 15, 2026. Results will be revised. Sharpe uses daily P&L and sample volatility, annualized by √365. Annual drawdowns reset each January.

## Data

[Daily](data/core/daily.csv) · [Weekly](data/core/weekly.csv) · [Monthly](data/core/monthly.csv) · [Annual](data/core/summary.csv)
