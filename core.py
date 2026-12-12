# Created and owned by Shoukhin.
import json,re,math
from pathlib import Path
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}",x):raise ValueError("invalid identifier")
    return x
def num(x,lo=0,hi=10**12):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid integer")
    return x
def text(x,limit=2000):
    if not isinstance(x,str) or not x.strip() or len(x)>limit or "\x00" in x:raise ValueError("invalid text")
    return x
def rows(x,limit=1000):
    if not isinstance(x,list) or len(x)>limit:raise ValueError("invalid list")
    return x
import hashlib,os
def name(s):
    if not isinstance(s,str) or len(s)>240 or not all(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,80}",v) and not v.endswith(".") for v in s.split("/")):raise ValueError("invalid relative path")
    return s
def table(d):
    if not isinstance(d,dict) or len(d)>1000:raise ValueError("manifest limit")
    out={}
    for k,v in d.items():
        n=name(k)
        if not isinstance(v,str) or not re.fullmatch(r"[a-f0-9]{64}",v):raise ValueError("bad digest")
        if n.casefold() in {p.casefold() for p in out}:raise ValueError("case collision")
        out[n]=v
    return out
def run(d):
    base,local,backup=(table(d[k]) for k in ("baseline","local","backup"));out=[]
    for k in sorted(set(base)|set(local)|set(backup)):
        b,l,r=base.get(k),local.get(k),backup.get(k)
        if l==r:a="unchanged"
        elif r==b and l is not None:a="copy_local_to_backup"
        elif l==b and r is not None:a="review_backup_change"
        elif l is None or r is None:a="review_missing_or_deleted"
        else:a="conflict"
        out.append({"path":k,"action":a})
    return {"actions":out}
def inventory(root):
    p=Path(root).resolve(strict=True);out={}
    if not p.is_dir():raise ValueError("directory required")
    total=0
    for base,dirs,files in os.walk(p,followlinks=False):
        for d in dirs:
            if (Path(base)/d).is_symlink():raise ValueError("symlink refused")
        for f in files:
            q=Path(base)/f;k=name(q.relative_to(p).as_posix())
            if q.is_symlink() or not q.is_file() or q.stat().st_size>64*1024**2 or len(out)>=1000:raise ValueError("unsupported entry")
            h=hashlib.sha256()
            with q.open("rb") as s:
                for b in iter(lambda:s.read(1048576),b""):
                    total+=len(b)
                    if total>512*1024**2:raise ValueError("inventory size limit")
                    h.update(b)
            out[k]=h.hexdigest()
    return table(out)
