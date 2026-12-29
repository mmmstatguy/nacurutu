"""Índice de un texto UTF-8 paginado por salto de página o marcador === PAGINA N ===."""
import hashlib
import json
import re
from pathlib import Path
import argparse


def pages(text):
    pattern=r"(?im)^===\s*P[ÁA]GINA\s+(\d+)\s*===\s*$"
    parts=re.split(pattern,text)
    if len(parts)>1:
        return list(zip(parts[1::2],parts[2::2]))
    return [(str(i),part) for i,part in enumerate(text.split("\f"),1)]


def lookup(text,term):
    return [{"pagina_archivo":i,"huella":hashlib.sha256(body.encode()).hexdigest(),
             "caracteres":len(body),"coincidencias":[line[:240] for line in body.splitlines()
             if term and term.casefold() in line.casefold()][:3]} for i,body in pages(text)
            if not term or term.casefold() in body.casefold()]


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("texto",type=Path)
    p.add_argument("--buscar",default="")
    a=p.parse_args()
    print(json.dumps(lookup(a.texto.read_text(encoding="utf-8-sig"),a.buscar),ensure_ascii=False,indent=2))
