# CurrentIQ | Buffer forward paper record

**Buffer-F1** begins with the December 15, 2026 PJM operating day. See the [forward ledger](../core/forward.csv) and [signed registration](../../proof/core/commitments/registration.json). Registration precedes the first decision. The historical run ends September 30. October through December 14 are outside both series.

## What is fixed

One simulated $5 million account starts without carried positions. Mechanical monthly estimation continues. No discretionary changes, retrospective additions or substitutions are allowed. Two consecutive 365-day blocks each contain 47 seven-day cycles followed by six six-day cycles. Each cycle requires submissions across all 2,162 directions among the 47 approved locations. The paths column counts distinct submitted directions that day. Repeated directions across days prevent summing that column to verify cycle coverage. Private orders are needed to verify the union.

**Input change from history.** Use first-version hourly PJM prices for signals. Where a required real-time node-hour is unavailable, use the arithmetic average of at least nine distinct valid five-minute provisional intervals out of twelve. Fewer observations block the decision. The provisional column counts substituted node-hours across the input panel, including history. Settlement always uses official hourly prices. This rule can change orders relative to a replay using later hourly releases.

## How to read the record

Each operating day has a decision window from 10:00 inclusive to 10:30 exclusive Eastern on the previous calendar day. A signed SHA-256 timestamp covers the public decision file, which binds the previous entry, frozen engine and a salted private commitment to orders and inputs. The UTC timestamp is the authority's time. GitHub publication may follow. A missed decision stays visible and disqualifies a complete run. Pending means official inputs or costs are still awaited. Unavailable dates have no performance. A missing future row makes no claim. The daily workflow flags overdue reporting.

The [fee conventions](fees.md) and [stress definitions](../risk/stress.md) carry forward. Volume is submitted hourly MW summed over delivery hours and simulated awarded MWh. Cash figures are US dollars. Base equals gross less reserve, admin, modeled impact, segment and fixed charges. Each reported amount is a simulation using available official vintages. Revision zero is the first report. New revisions retain old receipts and link their hashes. The ledger displays the latest reported vintage. No forward result is added to the development history.

Run `python3 scripts/verify.py` with Python 3.11+, OpenSSL and a trusted CA bundle. Windows installations may need tzdata and certifi. The verifier checks timestamps, continuity and aggregate arithmetic. A timestamp establishes existence by the indicated time. It cannot demonstrate execution, market depth, uniqueness of private decisions or accuracy of private fills. This is an evaluation only. No orders go to PJM.
