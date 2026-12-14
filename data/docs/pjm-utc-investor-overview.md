# CurrentIQ | PJM Up-to-Congestion Trading

## A capital and execution partnership for systematic congestion trading

CurrentIQ develops proposed PJM UTC portfolios. A partner would bring qualified access, collateral, execution expertise and risk oversight. The first decision is whether a smaller portfolio can absorb actual participant costs and still justify a forward evaluation.

[Three-page investor brief](currentiq-pjm-utc-investor-brief.pdf) · [Daily ledger](../core/daily.csv) · [Coverage](../core/coverage.csv)

![Cumulative modeled net and peak-to-trough drawdown. The shaded period covers initialization.](assets/pjm-utc-historical-performance.png)

[Chart values](assets/pjm-utc-historical-performance-data.csv) · [Calendar results](../core/summary.csv)

## What the simulation earned

The January 2021 to September 2026 replay generated $7,716,959 after modeled charges. The first 181 days contributed $270,232 before Buffer pricing. From July 2021 onward Buffer pricing covered 1,918 days and $7,446,727 of net cash. Both periods form one historical reconstruction. The $5 million account sets the initial simulation scale. No capital was deployed.

Of 22,712,731 proposed MWh across 2,784,157 tickets, 2,036,871 MWh received modeled awards. The quantity-weighted fill rate was 8.97%. The ledger earned $3.79 per filled MWh after allocating all modeled charges, including charges on unsuccessful proposals.

### Margin and available size

| January through September | 2025 | 2026 |
|---|---:|---:|
| Filled MWh per calendar day | 844 | 353 |
| Net per filled MWh | $5.24 | $11.43 |
| Net cash | $1,206,056 | $1,102,402 |

Higher unit margins could not fully replace lost volume. A partner should test how much size would clear at the assumed price and how often several positions could lose together. [Historical risk and execution tests](../risk/stress.md)

## What a partner should examine

1. **Reconcile evidence.** Pick one routine day and one large loss. Compare archived quotes, award assumptions, price vintages and modeled charges against participant practice. [Evidence](evidence.md) · [Fees](fees.md)
2. **Assess execution.** Test limited volume, partial awards and delayed receipts. Agree on the account, collateral and exposure limits before selecting a pilot size. [Submission and credit](submission-credit.md)
3. **Evaluate prospectively.** Freeze the model, decision deadline and evaluation rules. Obtain independently timestamped commitments and keep revisions visible. Any capital allocation requires a separate decision.

CurrentIQ would retain its research and software. A partner would control market participation, funding, execution and risk approval.

**James Kim, PhD · CurrentIQ LLC** · [james@currentiq.app](mailto:james@currentiq.app) · [currentiq.app](https://currentiq.app)

[Repository and verification](../../README.md)
