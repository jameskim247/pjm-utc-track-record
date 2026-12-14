"""Run from a clean checkout with Python 3.11 or newer."""
import sys
sys.dont_write_bytecode=True
import records,risk
from settlement import ROOT,require,digest,historical

def verify_tables():
    rows=historical()
    generated=records.build(rows)|risk.build(rows)
    for name,expected in generated.items():
        require((ROOT/name).read_bytes()==expected,'Calculation mismatch '+name)
    return rows,set(generated)
def verify():
    rows,allowed=verify_tables()
    import documents
    documents.verify(rows)
    allowed.update(documents.FILES)
    import forward
    allowed.update(forward.build()[0])
    allowed.add('scripts/forward.py')
    allowed.update('proof/core/settlements/'+r['date']+'.json' for r in rows)
    allowed.update('scripts/'+name+'.py' for name in ['verify','records','risk','settlement','documents'])
    allowed.update(['.github/workflows/verify.yml','.gitattributes','.gitignore'])
    manifest='proof/records.sha256'
    actual=set()
    for p in ROOT.rglob('*'):
        name=p.relative_to(ROOT).as_posix()
        if name.startswith('.git/'):continue
        require(not p.is_symlink(),'Symbolic link '+name)
        if p.is_file() and name!=manifest:actual.add(name)
    require(actual==allowed,'Unexpected or missing files '+repr(sorted(actual^allowed)[:5]))
    hashes=''.join(digest((ROOT/k).read_bytes())+'  '+k+'\n' for k in sorted(allowed))
    require((ROOT/manifest).read_bytes()==hashes.encode(),'File manifest mismatch')
    print(f'Verified {len(rows)} historical operating days and {len(allowed)} file hashes.')
if __name__=='__main__':verify()

