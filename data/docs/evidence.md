# CurrentIQ | Buffer evidence

The fixed replay spans January 1, 2021 through September 30, 2026. Earlier studies used these dates repeatedly, including for model selection. An earlier strategy failed a historical holdout. Its original ledger is unavailable for independent replay and its results are excluded here. No independent validation period remains in this history. Earlier parent inputs can embed older lookbacks. Publication times, initial connectivity and historical eligibility cannot all be independently verified.

## Public checks

Run `python3 scripts/verify.py` with Python 3.11 or newer. The verifier checks the complete calendar, canonical receipt digest, daily cash arithmetic, period summaries, cost sensitivities, cycle counts, document bindings and file manifest. Each [historical receipt](../../proof/core/settlements/) includes a digest binding retained private inputs. Historical hashes establish consistency, without proving decision timing or market execution. Aggregates cannot establish the unique identities of submitted paths. Detailed order and coverage review requires private diligence.

Weeks begin Monday. Cash drawdown is the largest decline from a running high starting at zero cumulative net in each window. The chart and daily drawdown series show declines as negative values. Tables report maximum loss magnitudes. Periods use all calendar days. Public Sharpe scales mean daily net divided by sample standard deviation by √365. Research Sharpe uses √365.25. Both use a zero benchmark. Annualized dollars use 365.25 days.

## Prospective evidence

The [forward record](forward.md) is separate from the historical release. Prospective decisions require independently signed timestamps on commitments before the decision cutoff. Private inputs and order details stay private. A timestamp establishes existence of a digest by a time. It cannot show that a market participant executed a trade. Pending settlements, missed or unverifiable decisions and dates outside the record must remain distinct. Corrections retain their original evidence and actual revision times. A historical reconstruction cannot replace a missed decision.

[File hashes](../../proof/records.sha256) · [Publication status](../core/publication.json)
