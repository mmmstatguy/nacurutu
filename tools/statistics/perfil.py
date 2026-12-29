"""Perfil compacto de CSV sin enviar filas ni inferir causalidad."""
import csv
import json
from argparse import ArgumentParser
from decimal import Decimal


def change(a,b):
    a,b=Decimal(a),Decimal(b)
    if not a.is_finite() or not b.is_finite():
        raise ValueError("Se necesitan dos magnitudes finitas")
    return {"diferencia":str(b-a),"porcentaje":None if not a else str(100*(b-a)/a)}


def profile(path,keys,separator=","):
    with open(path,encoding="utf-8-sig",newline="") as fd:
        reader=csv.reader(fd,delimiter=separator)
        fields=next(reader,[])
        if not fields or len(set(fields))!=len(fields) or not all(f.strip() for f in fields):
            raise ValueError("Encabezado vacío o ambiguo")
        idx=[fields.index(k) for k in keys]
        seen=set()
        missing=dict.fromkeys(fields,0)
        n=dup=bad=0
        for n,row in enumerate(reader,1):
            if len(row)!=len(fields):
                raise ValueError(f"Ancho inesperado en registro {n}")
            for k,v in zip(fields,row):
                missing[k]+=not v.strip()
            if idx:
                key=tuple(row[i].strip() for i in idx)
                if not all(key):
                    bad+=1
                    continue
                dup+=key in seen
                seen.add(key)
    return dict(filas=n,faltantes=missing,claves_incompletas=bad if idx else None,
                repeticiones_de_clave=dup if idx else None)


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    opt=p.add_mutually_exclusive_group(required=True)
    opt.add_argument("--csv")
    opt.add_argument("--cambio",nargs=2)
    p.add_argument("--clave",nargs="+",default=[])
    p.add_argument("--separador",default=",")
    a=p.parse_args()
    print(json.dumps(change(*a.cambio) if a.cambio else profile(a.csv,a.clave,a.separador),ensure_ascii=False))
