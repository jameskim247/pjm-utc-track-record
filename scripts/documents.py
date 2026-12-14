"""Build the landing page from the same settlement receipts as the public tables."""
from records import summary
from settlement import ROOT,require,digest
from itertools import groupby
import re

FILES={'README.md','data/risk/stress.md'}|{'data/docs/'+n for n in [
    'fees.md','submission-credit.md','evidence.md','pjm-utc-investor-overview.md',
    'currentiq-pjm-utc-investor-brief.pdf','assets/pjm-utc-historical-performance.png']}
def readme(rows):
    full=summary(rows);active=summary(rows[181:])
    annual=[]
    for year,g in groupby(rows,lambda r:r['date'][:4]):
        label=year+(' through September 30' if year=='2026' else '')
        annual.append(f"| {label} | ${summary(list(g))['net']:,.0f} |")
    years='\n'.join(annual)
    return f"""# CurrentIQ | PJM Up-to-Congestion Trading

**Systematic electricity-market trading research for capital and execution partners.**

CurrentIQ develops proprietary research and proposed daily portfolios for PJM Up-to-Congestion (UTC) trading. We are seeking a partner with qualified PJM market access, execution capacity, collateral and an agreed risk mandate.

**[Read the investor brief (PDF)](data/docs/currentiq-pjm-utc-investor-brief.pdf)** · **[Explore the detailed overview](data/docs/pjm-utc-investor-overview.md)**

## Historical paper results

January 1, 2021–September 30, 2026 · {len(rows):,} calendar days · $5 million simulated account

| Portfolio | Modeled net P&L | Maximum modeled drawdown |
|---|---:|---:|
| **Buffer, including initialization** | **${full['net']:,.0f}** | **${full['cash_drawdown']:,.0f}** |

Buffer pricing began July 1, 2021. The preceding six months earned ${full['net']-active['net']:,.0f} under inherited pricing. The remaining {active['days']:,} days contributed ${active['net']:,.0f} with Buffer pricing active.

**Execution capacity remains unverified.** Limiting each ticket to 10 MW reduced annualized modeled net from ${float(full['annual_net']):,.0f} to ${float(summary(rows,'10MW')['annual_net']):,.0f} at unchanged clearing prices. The 50 best days supplied 64.85% of total net.

**Basis.** Hypothetical historical research with no executed trades. The replay assumes price-taking awards and half fills on ties. Net cash deducts modeled reserve, administration, execution, ticket and fixed charges. Financing, actual market impact and participant-specific adjustments remain unresolved. Repeated strategy selection used this history. No independent test remains within it.

### Annualized daily P&L Sharpe

**{float(full['published_sharpe']):.3f}** across the full replay and **{float(active['published_sharpe']):.3f}** during active pricing. Published Sharpe uses mean daily net dollars divided by sample standard deviation, multiplied by √365 with a zero benchmark. The research convention uses √365.25 and gives {float(full['research_sharpe']):.3f} for the full replay. Annualized dollars use 365.25 days.

### Annual results

| Period | Modeled net P&L |
|---|---:|
{years}
| **Total** | **${full['net']:,.0f}** |

Totals use unrounded daily amounts. The simulated universe expanded to 47 locations. All 2,162 eligible directions were submitted in each applicable full-universe cycle, and 2,075 received simulated awards at least once.

### Forward paper record

**Buffer-F1** is registered from December 15, 2026. The [separate daily record](data/core/forward.csv) lists timestamped decisions, misses and settlement status. [Forward methodology](data/docs/forward.md) explains the provisional signal fallback and [registration](proof/core/commitments/registration.json). The historical figures above exclude every forward date.

## Data and verification

**Daily market updates** · The [forward CSV](data/core/forward.csv) records the decision first. Starting at 1:31 pm Eastern on the preceding day, the publisher checks for complete PJM day-ahead prices and reports simulated cleared MWh. After delivery it checks for complete official hourly real-time prices and reports the first modeled gross P&L before fees. Checks repeat daily, including weekends. Blank fields mean unavailable or pending. DA and RT timestamps are capture times. The first gross mark stays fixed. Settlement columns report the latest cost-adjusted calculation and revisions separately. These are paper results.

[Daily](data/core/daily.csv) · [Weekly](data/core/weekly.csv) · [Monthly](data/core/monthly.csv) · [Annual](data/core/summary.csv) · [Reconciliation](data/core/reconciliation.csv) · [Coverage](data/core/coverage.csv) · [Status](data/core/publication.json)

[Risk and stress tests](data/risk/stress.md) · [Fees](data/docs/fees.md) · [Submission and credit](data/docs/submission-credit.md) · [Evidence](data/docs/evidence.md) · [File hashes](proof/records.sha256)

Run `python3 scripts/verify.py` from the repository root to check aggregate receipts, calculations, document bindings and file integrity. Historical hashes cannot establish when a decision was made. Order details remain private.

## Explore a partnership

Begin with a technical review of a routine day and a loss day. Reconcile modeled awards and charges, assess feasible size and credit, then agree on limits for a prospective evaluation.

**James Kim, PhD · CurrentIQ LLC · [james@currentiq.app](mailto:james@currentiq.app)** · [currentiq.app](https://currentiq.app)
""".encode()

def verify(rows):
    require((ROOT/'README.md').read_bytes()==readme(rows),'README mismatch')
    for name in FILES:
        if name.endswith('.md'):
            f=ROOT/name
            for link in re.findall(r'\]\(([^)]+)\)',f.read_text(encoding='utf8')):
                if link.startswith(('https://','mailto:')):continue
                target=(f.parent/link).resolve()
                require(target.is_relative_to(ROOT) and target.exists(),'Invalid link '+link)
    require(digest(b''.join((ROOT/k).read_bytes() for k in sorted(FILES)))==BINDING,'Document snapshot mismatch')

BINDING='add0129c830a7eccf01dc7aa36f4c638f904fa74c465600423b5239da75ba4e9'

