"""Independent timestamp verification and a separate prospective calendar."""
from settlement import *
from datetime import datetime,timezone,time
from zoneinfo import ZoneInfo
import subprocess,shutil,ssl,os,csv,io
ET=ZoneInfo('America/New_York')
START=date(2026,12,15)
PATH='proof/core/commitments/'
KEYS='bids mw mwh gross reserve admin impact segments fixed base stress severe'.split()
def signed(blob,filename):
    binary=shutil.which('openssl') or 'C:/Program Files/Git/usr/bin/openssl.exe'
    def run(*args):
        return subprocess.run([binary,'ts',*args],check=True,capture_output=True,env={**os.environ,'LC_ALL':'C'},timeout=30).stdout.decode()
    path=str(ROOT/filename)
    result=run('-reply','-in',path,'-text')
    require('Hash Algorithm: sha256' in result,'Timestamp algorithm')
    at=datetime.strptime(re.search('Time stamp: (.*)',result)[1],'%b %d %H:%M:%S %Y GMT').replace(tzinfo=timezone.utc)
    ca=ssl.get_default_verify_paths().cafile
    if not ca:
        import certifi
        ca=certifi.where()
    out=run('-verify','-in',path,'-digest',digest(blob),'-CAfile',ca,'-attime',str(int(at.timestamp())))
    require('Verification: OK' in out,'Timestamp verification')
    return at
def cutoff(day):
    return datetime.combine(day-timedelta(days=1),time(10,30),ET)
from functools import lru_cache
@lru_cache(maxsize=1)
def build():
    files=set()
    def get(name):
        files.add(name)
        return (ROOT/name).read_bytes()
    def read(name,fields):
        raw=get(name)
        obj=json.loads(raw)
        require(canonical(obj)==raw and set(obj)==set(fields.split()),'Invalid fields '+name)
        return obj
    def hashed(x):require(re.fullmatch('[a-f0-9]{64}',x),'Digest')
    reg=read(PATH+'registration.json','start engine policy version')
    hashed(reg['engine'])
    require(reg['start']==str(START) and reg['version']=='Buffer-F1' and reg['policy']==digest(get('data/docs/forward.md')),'Registration mismatch')
    files.add(PATH+'registration.tsr')
    require(signed(canonical(reg),PATH+'registration.tsr')<cutoff(START)-timedelta(minutes=30),'Late registration')
    prev=digest(canonical(reg))
    data=[];settled=miss=0
    for i in range(730):
        day=START+timedelta(days=i)
        prefix=PATH+str(day)
        if not (ROOT/(prefix+'.json')).exists():break
        obj=read(prefix+'.json','date previous status engine private_sha256 paths provisional')
        require(obj['date']==str(day) and obj['previous']==prev and obj['engine']==reg['engine'],'Continuity')
        prev=digest(canonical(obj))
        status=obj['status']
        row=dict(date=str(day),decision=status,timestamp_utc='',paths=obj['paths'],provisional=obj['provisional'],settlement='pending',revision='')
        if status=='missed':
            require(obj['private_sha256'] is None and obj['paths']==obj['provisional']==0,'Missed decision')
            row['settlement']='unavailable';miss+=1
        else:
            require(status=='sealed' and type(obj['paths']) is int and 0<obj['paths']<=2162 and type(obj['provisional']) is int and obj['provisional']>=0,'Decision')
            hashed(obj['private_sha256'])
            files.add(prefix+'.tsr')
            at=signed(canonical(obj),prefix+'.tsr')
            require(cutoff(day)-timedelta(minutes=30)<=at<cutoff(day),'Decision window')
            row['timestamp_utc']=at.isoformat()
            for stage in ('da','rt'):
                name=f'proof/core/market/{day}-{stage}.json'
                if not (ROOT/name).exists():break
                mark=read(name,'date stage decision observed evidence submitted filled gross')
                require(mark['decision']==prev and mark['date']==str(day) and mark['stage']==stage,'Market link')
                hashed(mark['evidence'])
                observed=datetime.fromisoformat(mark['observed'])
                require(observed>=datetime.combine(day+timedelta(days=1) if stage=='rt' else day-timedelta(days=1),time(0) if stage=='rt' else time(11),ET) and observed>at,'Market time')
                require(type(mark['submitted']) is int and type(mark['filled']) in [float,int] and mark['submitted']>=mark['filled']>=0 and mark['filled']*2%1==0,'Market volumes')
                if stage=='da':
                    require(mark['gross'] is None,'Premature gross')
                    row.update(da_utc=mark['observed'],submitted_mwh=mark['submitted'],da_filled_mwh=mark['filled'])
                else:
                    require(mark['filled']==row['da_filled_mwh'] and mark['submitted']==row['submitted_mwh'] and observed>=datetime.fromisoformat(row['da_utc']),'DA mismatch')
                    require(re.fullmatch(r'-?[0-9]+[.][0-9]{9}',mark['gross']),'Gross format')
                    row.update(rt_utc=mark['observed'],first_gross_usd=mark['gross'])
            folder='proof/core/settlements/forward/'+str(day)+'/'
            last=None
            for j,p in enumerate(sorted((ROOT/folder).glob('*.json'))):
                name=folder+f'{j:06d}.json'
                require(p.name==name.split('/')[-1],'Revision gap')
                r=read(name,'previous decision evidence recorded_utc cash')
                require(r['previous']==last and r['decision']==prev and set(r['cash'])==set(KEYS),'Revision link')
                hashed(r['evidence'])
                require(datetime.fromisoformat(r['recorded_utc'])>at,'Revision date')
                last=digest(canonical(r))
                x={k:D(v) for k,v in r['cash'].items()}
                require(all(v.is_finite() for v in x.values()) and x['mw']>=x['mwh']>=0 and x['mw']>=x['bids']>=obj['paths'],'Volumes')
                costs=sum(x[k] for k in 'reserve admin impact segments fixed'.split())
                require(abs(x['gross']-costs-x['base'])<D('.000001') and abs(x['impact']-x['mwh']/10)<D('.000001'),'Cash bridge')
                row.update(r['cash'],settlement='reported',revision=j)
            if last:settled+=1
        data.append(row)
    f=io.StringIO()
    w=csv.DictWriter(f,fieldnames='date decision timestamp_utc paths provisional da_utc submitted_mwh da_filled_mwh rt_utc first_gross_usd settlement revision'.split()+KEYS,lineterminator='\n')
    w.writeheader();w.writerows(data)
    info=dict(status='registered' if not data else 'tracking' if len(data)<730 else 'window_closed',days=len(data),settled=settled,missed=miss,start=str(START),through=data[-1]['date'] if data else None)
    return files,f.getvalue().encode(),info
if __name__=='__main__':
    info=build()[2]
    require(info['days']==730 or datetime.now(timezone.utc)<cutoff(START+timedelta(days=info['days']))+timedelta(hours=3),'Overdue decision record')
    print(info)
