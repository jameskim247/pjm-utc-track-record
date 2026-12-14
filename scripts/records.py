"""Regenerate aggregate tables with calendar-day, zero-benchmark statistics."""
import csv,io
from datetime import date,timedelta
from statistics import stdev
from itertools import groupby
from decimal import Decimal as D
from settlement import canonical,require,ANCHOR

def csv_bytes(rows):
    f=io.StringIO()
    w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
    w.writeheader();w.writerows(rows)
    return f.getvalue().encode()
def pick(row,fields):return {k:row[k] for k in fields.split()}
def ratio(a,b):return format(a/b,'.9f') if b else ''
def curve(xs):
    level=peak=D(0)
    for x in xs:
        level+=x;peak=max(level,peak)
        yield level,level-peak
def summary(rows,key='base'):
    x=[r[key] for r in rows]
    total=sum(x);avg=total/len(x)
    sd=stdev(x) if len(x)>1 else D(0)
    qty=sum(r['mw'] for r in rows);vol=sum(r['mwh'] for r in rows)
    return dict(first=rows[0]['date'],last=rows[-1]['date'],days=len(rows),
        net=total,annual_net=format(avg*D('365.25'),'.6f'),worst_day=min(x),
        cash_drawdown=-min(dd for _,dd in curve(x)),
        published_sharpe=ratio(avg*D(365).sqrt(),sd),research_sharpe=ratio(avg*D('365.25').sqrt(),sd),
        tickets=int(sum(r['bids'] for r in rows)),submitted_mwh=qty,filled_mwh=vol,fill_rate=ratio(vol,qty),net_per_fill=ratio(total,vol))
def build(rows):
    daily=[];chart=[];recon=[];coverage=[];out={}
    for r,(cash,dd) in zip(rows,curve(r['base'] for r in rows)):
        row=dict(date=r['date'],cumulative_net=cash,drawdown=dd)
        chart.append(row)
        daily.append(dict(**row,status='historical_replay',phase='initialization' if r['cycle']<0 else 'buffer',
            tickets=int(r['bids']),submitted_mwh=r['mw'],filled_mwh=r['mwh'],fill_rate=ratio(r['mwh'],r['mw']),
            gross=r['gross'],net=r['base'],receipt_sha256=r['receipt_sha256']))
        recon.append(pick(r,'date gross reserve admin impact segments fixed base receipt_sha256'))
    out['data/docs/assets/pjm-utc-historical-performance-data.csv']=csv_bytes(chart)
    for idx,g in groupby(rows,lambda r:r['cycle']):
        a=list(g)
        if idx<0:continue
        coverage.append(dict(cycle=idx,first=a[0]['date'],last=a[-1]['date'],days=len(a),
            eligible=a[0]['eligible_paths'],submitted=a[0]['cycle_paths'],min_daily_paths=min(r['submitted_paths'] for r in a)))
    require(sum(x['submitted'] for x in coverage)==574016,'Coverage count')
    def monday(r):
        day=date.fromisoformat(r['date'])
        return (day-timedelta(days=day.weekday())).isoformat()
    tables=dict(daily=daily,reconciliation=recon,coverage=coverage)
    for name,key in [('weekly',monday),('monthly',lambda r:r['date'][:7]),('summary',lambda r:r['date'][:4])]:
        tables[name]=[dict(period=k,**summary(list(g))) for k,g in groupby(rows,key)]
    for name,table in tables.items():out['data/core/'+name+'.csv']=csv_bytes(table)
    info=dict(portfolio='Buffer',currency='USD',historical=summary(rows),active_pricing=summary(rows[181:]),
        positive_months=sum(x['net']>0 for x in tables['monthly']),months=len(tables['monthly']),
        forward=__import__('forward').build()[2],funded_trading_enabled=False,
        historical_anchor=ANCHOR,calendar='Eastern operating dates. Weeks begin Monday. Period drawdowns reset at the start of each window.',
        evidence='Retrospective development replay. No contemporaneous order timestamps or independent capacity validation.')
    import json
    out['data/core/publication.json']=canonical(json.loads(json.dumps(info,default=str)))
    out['data/core/forward.csv']=__import__('forward').build()[1]
    return out

