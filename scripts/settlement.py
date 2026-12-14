"""Public receipt checks. The embedded digest fixes the entire historical release."""
from datetime import date,timedelta
from decimal import Decimal as D
from hashlib import sha256
from pathlib import Path
import json,re

ROOT=Path(__file__).resolve().parents[1]
ANCHOR='34410b7a8223d8ff3917c13847a863de87359aec6deb98d2edee68d0fbd24395'
AMOUNTS='gross reserve admin impact segments fixed base stress severe mw mwh bids 5MW 10MW extra_25c'.split()
FIELDS=set(AMOUNTS+'date source evidence_sha256 cycle eligible_paths submitted_paths cycle_paths'.split())
def require(ok,msg):
    if not ok:raise ValueError(msg)
def canonical(obj):
    return (json.dumps(obj,sort_keys=True,separators=(',',':'))+'\n').encode()
def digest(data):return sha256(data).hexdigest()
def historical():
    hashes={};rows=[]
    start=date(2021,1,1)
    schedule=[(-1,0)]*181
    cycle=0
    for length,paths in [(92,1980),(1531,2070),(295,2162)]:
        n=(length+6)//7
        for j in range(n):
            schedule.extend([(cycle,paths)]*(length//n+int(j<length%n)))
            cycle+=1
    require(len(schedule)==2099 and cycle==276,'Wrong coverage calendar')
    for j,(block,count) in enumerate(schedule):
        key=(start+timedelta(days=j)).isoformat()
        raw=(ROOT/'proof/core/settlements'/f'{key}.json').read_bytes()
        rec=json.loads(raw)
        require(raw==canonical(rec) and set(rec)==FIELDS and rec['date']==key and rec['source']=='replay',key+' schema')
        require(re.fullmatch('[0-9a-f]{64}',rec['evidence_sha256']),key+' binding')
        require((rec['cycle'],rec['eligible_paths'],rec['cycle_paths'])==(block,count,count),key+' cycle')
        for col in AMOUNTS:
            x=D(rec[col]);require(x.is_finite() and format(x,'.9f')==rec[col],key+' precision')
            rec[col]=x
        require(0<=rec['mwh']<=rec['mw'] and 0<=rec['submitted_paths']<=rec['bids']<=rec['mw'],key+' volume')
        costs=sum(rec[k] for k in ['reserve','admin','impact','segments','fixed'])
        require(abs(rec['base']+costs-rec['gross'])<D('0.000001'),key+' net')
        require(rec['impact']==D('0.1')*rec['mwh'] and abs(rec['base']-rec['extra_25c']-D('.25')*rec['mwh'])<D('.000001'),key+' execution')
        hashes[key]=rec['receipt_sha256']=digest(raw)
        rows.append(rec)
    require(digest(canonical(hashes))==ANCHOR,'Unexpected historical receipt set')
    return rows

