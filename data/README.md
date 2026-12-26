# PJM UTC · CSV guide

[Strategy and portfolio overview](../README.md) · [Calculation methods](../methodology.md) · [Investor brief](../investor-brief.pdf)

**Simulated results from January 1, 2023 through November 30, 2026.** Every folder describes one alternative. All P&L figures include modeled own-price impact and settlement charges. Each portfolio models its bids together. See the [results](../README.md#results) for context.

## Files by strategy and portfolio

| Alternative | Daily | Weekly | Monthly | Annual | Performance | Capital |
|:---|:---|:---|:---|:---|:---|:---|
| Balanced | [Daily](strategies/balanced/daily.csv) | [Weekly](strategies/balanced/weekly.csv) | [Monthly](strategies/balanced/monthly.csv) | [Annual](strategies/balanced/annual.csv) | [Performance](strategies/balanced/performance.csv) | [Capital](strategies/balanced/capital.csv) |
| Short | [Daily](strategies/short/daily.csv) | [Weekly](strategies/short/weekly.csv) | [Monthly](strategies/short/monthly.csv) | [Annual](strategies/short/annual.csv) | [Performance](strategies/short/performance.csv) | [Capital](strategies/short/capital.csv) |
| Long | [Daily](strategies/long/daily.csv) | [Weekly](strategies/long/weekly.csv) | [Monthly](strategies/long/monthly.csv) | [Annual](strategies/long/annual.csv) | [Performance](strategies/long/performance.csv) | [Capital](strategies/long/capital.csv) |

Start with **performance.csv** to compare the alternatives, then open **annual.csv** to see how results varied by year. Use **daily.csv** to reproduce the cumulative P&L chart or compare daily correlations. The examples below come from Balanced.

## Reading the columns

- Dates use YYYY-MM-DD in the market operating calendar. Periods include both endpoints. The folder name identifies the strategy or portfolio.
- Dollar fields use USD. The export retains six decimal places so daily sums reconcile with longer periods. Round the final sum for display.
- Fields ending in _pct use percentage points. A value of 8.2500 means 8.25%. Sharpe is a unitless ratio. Counts are whole numbers.
- Trading P&L and ROC exclude cash interest, financing, management and partner fees, taxes and operating overhead.
- A zero means a measured zero. All 1,430 dates in the stated window are present. A partial calendar period has fewer included days than calendar days.

## 1. Daily · 1,430 rows

One row per operating date. The two running measures continue across calendar years.

```csv
date,pnl,cumulative_pnl,drawdown
2026-11-30,9797.240000,4230342.610000,-11637.400000
```

| Column | Meaning |
|:---|:---|
| `date` | Operating date of the trading result. |
| `pnl` | Net trading profit or loss for the day. |
| `cumulative_pnl` | Sum of daily P&L from the first day through this date, starting at zero. |
| `drawdown` | Cumulative P&L minus its highest value so far, including the zero starting point. Zero means a recovered or new high. |

[Market inputs, coverage and estimation limits](../methodology.md#market-inputs-and-coverage)

## 2. Weekly · 206 rows

Weeks run Monday through Sunday. Boundary weeks count only the days in the record. The last week ends on November 30, 2026. The example uses the preceding complete week.

```csv
period_start,period_end,days,calendar_days,pnl,max_drawdown,worst_day,positive_days
2026-11-23,2026-11-29,7,7,11710.020000,-11329.810000,-11236.250000,5
```

## 3. Monthly · 47 rows

Each row covers a calendar month. November 2026 recorded **157,822.61 USD** over 30 days. Of those, 17 were profitable.

```csv
period_start,period_end,days,calendar_days,pnl,max_drawdown,worst_day,positive_days
2026-11-01,2026-11-30,30,30,157822.610000,-33763.930000,-15980.540000,17
```

### Columns shared by weekly and monthly files

| Column | Meaning |
|:---|:---|
| `period_start` | First included date. |
| `period_end` | Last included date. |
| `days` | Number of daily results included, including days with zero P&L. |
| `calendar_days` | Days in the entire calendar period. A full week has seven. A month has 28 to 31. |
| `pnl` | Sum of daily net P&L for the period. |
| `max_drawdown` | Deepest dollar decline from a running high within this period. The calculation restarts at zero at the start of each period. |
| `worst_day` | Lowest daily P&L in the period. It can be positive if every day was profitable. |
| `positive_days` | Number of dates with net P&L strictly above zero. |

Only P&L and counts for non-overlapping periods can be added. Recompute drawdown from daily P&L over the desired period. A loss can span two calendar periods.

## 4. Annual · 4 rows

One row per calendar year, through November 30, 2026. The first row starts on January 1, 2023. The last row contains 334 of 365 days. Its P&L excludes later dates.

```csv
year,period_start,period_end,days,calendar_days,pnl,max_drawdown,worst_day,sharpe,positive_months,months
2026,2026-01-01,2026-11-30,334,365,1041654.670000,-203665.630000,-125068.770000,2.3817,10,11
```

The date bounds, day counts, P&L, drawdown and worst day use the definitions above. These additional fields describe performance within each year.

| Column | Meaning |
|:---|:---|
| `year` | Calendar year of delivery. |
| `sharpe` | Mean of daily P&L divided by its sample standard deviation, multiplied by the square root of 365. Includes zero days. |
| `positive_months` | Number of included calendar months whose total P&L was above zero. |
| `months` | Number of included months, including losing and flat months. |

## 5. Performance · 1 row

The full-period summary used in the headline comparison. This file uses the complete daily series for Sharpe, drawdown and the worst day.

```csv
period_start,period_end,days,total_pnl,annualized_pnl,sharpe,annualized_roc_pct,max_drawdown,max_drawdown_pct,worst_day,positive_months,months
2023-01-01,2026-11-30,1430,4230342.610000,1079772.764091,3.2792,76.7248,-203665.630000,-14.4718,-125068.770000,41,47
```

| Column | Meaning |
|:---|:---|
| `period_start`, `period_end`, `days` | First date, last date and number of observations in the entire record. |
| `total_pnl` | Sum of all daily net results. Equals the last daily `cumulative_pnl`. |
| `annualized_pnl` | Total P&L divided by days, multiplied by 365. |
| `sharpe` | Annualized daily Sharpe over the whole record. |
| `annualized_roc_pct` | Annualized P&L divided by the full-period modeled funding requirement, multiplied by 100. |
| `max_drawdown`, `max_drawdown_pct` | Deepest decline in USD and as a signed percentage of modeled funding. Drawdown runs continuously across year boundaries. |
| `worst_day` | Lowest daily P&L in the record, in USD. |
| `positive_months`, `months` | Profitable months and total months in the record. |

## 6. Capital · 5 rows

Four calendar periods and one `full` row. The file contains returns and downside as percentages. The funding amounts and assumptions are in [Capital and return](../methodology.md#capital-and-return).

```csv
period,period_start,period_end,roc_pct,max_drawdown_pct,worst_day_pct
full,2023-01-01,2026-11-30,300.5932,-14.4718,-8.8869
```

| Column | Meaning |
|:---|:---|
| `period` | Calendar year or `full` for the entire record. Use the year to match `annual.csv`. |
| `period_start`, `period_end` | Inclusive dates covered by the row. |
| `roc_pct` | P&L for the stated period divided by modeled funding, multiplied by 100. No compounding or annualization. |
| `max_drawdown_pct` | Most negative within-period drawdown as a percentage of funding. |
| `worst_day_pct` | Lowest daily P&L during the period as a percentage of funding. |

Each alternative uses one fixed full-history funding denominator for all five rows. For Balanced, the cumulative trading ROC was **300.59%** across 1430 days. Multiplying that percentage by 365 and dividing by 1430 gives the **76.72% annualized trading ROC** in `performance.csv`. Neither figure estimates what a smaller pilot would earn.

[Return to overview](../README.md)
