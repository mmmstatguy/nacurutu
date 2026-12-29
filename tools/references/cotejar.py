"""Cruza claves de citas y fichas locales. No valida externamente un DOI."""
import argparse
import json
from pathlib import Path
from collections import Counter


def check(data):
    rows=data["obras"]
    counts=Counter(r["id"] for r in rows)
    cites=set(data["citas"])
    return dict(sin_ficha=sorted(cites-counts.keys()),sin_cita=sorted(counts.keys()-cites),
                repetidas=sorted(k for k,n in counts.items() if n>1),
                por_verificar=[r["id"] for r in rows if not all(r.get(k) for k in
                ("autor","anio","titulo","fuente","localizador")) or r.get("alcance")!="original"])


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("bibliografia",type=Path)
    print(json.dumps(check(json.loads(p.parse_args().bibliografia.read_text(encoding="utf-8-sig")))))
