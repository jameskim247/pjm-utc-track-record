# CurrentIQ | Buffer risk and stress tests

**Historical simulation, January 2021 through September 2026.** These scenarios apply to the frozen submitted portfolio at unchanged market prices. They are neither probability estimates nor loss limits.

| Case | Annualized net | Research Sharpe | Maximum cash drawdown |
|---|---:|---:|---:|
| Base | $1,342,839 | 3.174 | $244,573 |
| Extra $0.25 per filled MWh | $1,254,229 | 2.985 | $249,205 |
| Combined stress | $1,023,734 | 2.480 | $260,292 |
| Severe stress | $680,875 | 1.674 | $424,649 |
| 10 MW per ticket | $804,374 | 2.924 | $206,747 |
| 5 MW per ticket | $478,798 | 2.719 | $146,711 |

Combined stress uses $0.50 total execution cost per awarded MWh and 125% of modeled reserve charges. Within $0.25 of the limit, losing unit cash receives full size and favorable unit cash receives no award. Severe stress uses $1.00, 150% and a $0.50 band. Ticket caps clip individual quantities while keeping prices and fixed charges unchanged. They do not estimate market depth. Both annualization conventions in this table use 365.25 days.

## Losses and dependence on exceptional days

- November 17–21, 2021 produced the deepest base drawdown. November 20 alone lost $114,792.
- On October 20, 2025 at 23:00 UTC, 803 awarded MWh lost $91,798 in one hour, including ticket charges and excluding daily fixed overhead. This hourly aggregate requires private order review.
- The top 50 days supplied 64.85% of total net. Median daily cash was $107 and mean daily cash was $3,676. Missing a handful of events can materially change a year's return.

[Scenario totals](stress.csv) · [Stress cash](stress_daily.csv) · [Execution cash](execution_daily.csv) · [Costs](../docs/fees.md)
