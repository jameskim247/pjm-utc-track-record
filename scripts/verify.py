"""Check the published aggregate record using only the Python standard library."""
import csv,datetime as dt,hashlib,re,statistics,math,sys
from decimal import Decimal as D
from pathlib import Path
from zoneinfo import ZoneInfo
from xml.etree import ElementTree
root=Path(__file__).resolve().parents[1]
def rows(name):
 with (root/f'data/core/{name}.csv').open(encoding='utf8',newline='') as f:return list(csv.DictReader(f))
def validate():
 data=rows('daily')
 assert __debug__ and list(data[0])==['id','date','pnl','cumulative_pnl','drawdown','status']
 assert len({r['id'] for r in data})==len(data)
 total=high=dd=D(0);vals=[]
 for i,r in enumerate(data):
    assert r['date']==str(dt.date(2023,1,1)+dt.timedelta(days=i))
    if r['pnl']=='':
        assert r['status'] in ('pending','recovery_pending','awaiting_final','awaiting_rates')
        assert r['cumulative_pnl']==r['drawdown']==''
        continue
    assert r['status']=='reported' or r['status']=='provisional' and '2026-11-01'<=r['date'] and r['date']<=str(dt.datetime.now(ZoneInfo('America/New_York')).date())
    x=D(r['pnl']);assert x.is_finite()
    vals.append(x);total+=x;high=max(high,total);dd=min(dd,total-high)
    assert (D(r['cumulative_pnl']),D(r['drawdown']))==(total,total-high)
 estimates=[r['date'] for r in data if r['status']=='provisional']
 for month,n in ([('2026-11',30),('2026-12',14)] if 'Up-to-Congestion' in (root/'README.md').read_text() else []):
    assert sum(d.startswith(month) for d in estimates if d<="2026-12-14") in (0,n)
 for name in ('weekly','monthly','summary'):
    cursor=0
    for r in rows(name):
        assert r['period_start']==data[cursor]['date']
        first=cursor
        def group(day):
            d=dt.date.fromisoformat(day)
            return d.isocalendar()[:2] if name=='weekly' else day[:7 if name=='monthly' else 4]
        v=h=loss=D(0);items=[]
        while cursor<len(data) and data[cursor]['date']<=r['period_end']:
            day=data[cursor];cursor+=1
            if day['pnl']!='':
                x=D(day['pnl']);items.append(x);v+=x;h=max(h,v);loss=min(loss,v-h)
        assert data[cursor-1]['date']==r['period_end']
        assert group(r['period_start'])==group(r['period_end'])
        assert cursor==len(data) or group(data[cursor]['date'])!=group(r['period_start'])
        states={x['status'] for x in data[first:cursor]}
        if 'provisional' in states:
            assert r['status']==('partial_provisional' if len(items)<cursor-first else 'provisional')
        else:assert r['status']==(next(iter(states)) if len(states)==1 else 'partial' if items else 'pending')
        assert (r['reported_days'],r['calendar_days'])==(str(len(items)),str(cursor-first))
        if items:assert tuple(D(r[k]) for k in ('pnl','max_drawdown','worst_day'))==(v,loss,min(items))
        else:assert r['pnl']==r['max_drawdown']==r['worst_day']==''
    assert cursor==len(data)
 ratio=float(statistics.mean(vals)/statistics.stdev(vals))*math.sqrt(365)
 for f in [root/'README.md',*list((root/'data/docs').glob('*.md'))]:
    text=f.read_text(encoding='utf8')
    assert ('**Provisional net P&L' in text)==bool(estimates)
    if estimates:
        assert estimates[0] in text and estimates[-1] in text and 'December 15, 2026' in text
        assert text.index('**Provisional net P&L')<text.index('| Cumulative P&L')
    assert 'Sharpe' in text and 'Simulated' in text and '## Risk' in text and f'{ratio:.3f}' in text
    assert f'${total:,.0f}' in text and f'${-dd:,.0f}' in text
    for path in re.findall(r'\]\(([^)]+)\)',text):
        p=(f.parent/path).resolve();assert p.is_relative_to(root) and p.is_file()
 assert len(list(root.rglob('*.csv')))==4 and not list((root/'data').rglob('*.json'))
 ElementTree.parse(root/'data/docs/assets/performance.svg')
 assert ('provisional' in (root/'data/docs/assets/performance.svg').read_text().lower())==bool(estimates)
 assert len(list((root/'data/docs').glob('*.pdf')))==1
 manifest=(root/'proof/records.sha256').read_text().splitlines()
 for entry in manifest:
    h,p=entry.split('  ');f=(root/p).resolve()
    assert f.is_relative_to(root) and hashlib.sha256(f.read_bytes()).hexdigest()==h
 if '--require-current' in sys.argv:
    assert dt.date.fromisoformat(data[-1]['date'])>=dt.datetime.now(ZoneInfo('America/Los_Angeles')).date()-dt.timedelta(days=3)
 print('Verified aggregate results')
if __name__=='__main__':validate()
