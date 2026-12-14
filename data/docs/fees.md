# CurrentIQ | PJM modeled charges

Buffer is a historical price-taking simulation. The first archived day-ahead sink price less source price is compared with the limit. A lower spread receives full quantity, equality to six decimals receives half and a higher spread receives zero. For filled MWh, gross cash uses the final real-time path spread less the final day-ahead path spread. Each hourly path MWh is counted once.

| Full replay | USD |
|---|---:|
| Gross modeled cash | 9,401,308.11 |
| Sink reserve charges | −1,192,285.33 |
| Administration | −128,738.54 |
| Execution allowance | −203,687.10 |
| Ticket charges | −107,237.48 |
| Fixed charges | −52,401.12 |
| **Net from unrounded amounts** | **7,716,958.54** |

The execution allowance is $0.10 per filled MWh. Ticket charges apply even without an award. Reserve estimates use historical sink rates with regional proxies where necessary. Charges are modeled assumptions. Financing, market impact and actual participant-specific adjustments remain unresolved.

The [daily reconciliation](../core/reconciliation.csv) uses positive deductions. Subtract reserve, admin, impact, segments and fixed from gross. The impact column records the execution allowance. A difference of a cent in the displayed total can arise from rounding individual components.

[Execution sensitivity](../risk/stress.md) · [Overview](pjm-utc-investor-overview.md)
