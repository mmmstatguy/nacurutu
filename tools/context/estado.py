"""Validar un estado, recuperar dependencias y registrar una reentrega sin sobrescribir."""
import argparse
import json
from pathlib import Path

TYPES = {"pregunta","hipotesis","variable","metodologia","resultado","evidencia",
         "conclusion","decision","limitacion","observacion"}
STATUSES = {"vigente","pendiente","parcial","resuelta","resuelta por acotación","por verificar"}


def validate(state):
    for key in ("proyecto","version","elementos"):
        if key not in state or not state[key]:
            raise ValueError("Falta "+key)
    items = state["elementos"]
    if not all(isinstance(state[k],str) for k in ("proyecto","version")):
        raise ValueError("Proyecto y versión deben ser textos")
    if not isinstance(items,dict):
        raise ValueError("Elementos debe ser un mapa por identificador")
    for key,item in items.items():
        if item.get("tipo") not in TYPES or item.get("estado") not in STATUSES:
            raise ValueError("Tipo o estado inválido en "+key)
        if not all(isinstance(item.get(f),str) and item[f].strip() for f in ("texto","ubicacion")):
            raise ValueError("Falta afirmación o localizador en "+key)
        if not isinstance(item.get("depende"),list) or not set(item["depende"]) <= items.keys():
            raise ValueError("Referencia faltante en "+key)
        if item["tipo"] in ("resultado","conclusion") and not item["depende"]:
            raise ValueError("Sin fundamento registrado en "+key)
    # Las relaciones argumentales pueden formar ciclos, las dependencias de datos no.
    seen=set()
    while len(seen)<len(items):
        ready={k for k,v in items.items() if k not in seen and set(v["depende"])<=seen}
        if not ready:
            raise ValueError("Dependencia circular")
        seen.update(ready)
    return items


def context(state, key):
    items=validate(state)
    todo=[key]
    result={}
    while todo:
        k=todo.pop()
        if k not in result:
            result[k]=items[k]
            todo.extend(items[k]["depende"])
    return result


def compare(old,new):
    a,b=validate(old),validate(new)
    if old["proyecto"]!=new["proyecto"] or old["version"]==new["version"]:
        raise ValueError("Se requieren versiones distintas del mismo proyecto")
    def facts(obj):
        return [obj.get(field) for field in ("tipo","texto","depende","huella")]
    changed={k for k in a.keys()&b.keys() if facts(a[k])!=facts(b[k])}
    pending=changed | (b.keys()-a.keys())
    while True:
        more={k for k,v in b.items() if pending.intersection(v["depende"])}-pending
        if not more:
            break
        pending.update(more)
    previous={k:a[k] for k in a if a[k]!=b.get(k)}
    for k in pending:
        previous.update({k:a[k]} if k in a else {})
        b[k]["estado"]="por verificar"
    return dict(anterior=old["version"],actual=new["version"],cambios=sorted(changed),
                retirados=sorted(a.keys()-b.keys()),nuevos=sorted(b.keys()-a.keys()),
                revisar=sorted(pending),historial=previous,estado=new)


def read(p):
    def unique(pairs):
        data=dict(pairs)
        if len(data)!=len(pairs):
            raise ValueError("Identificador duplicado")
        return data
    return json.loads(Path(p).read_text(encoding="utf-8-sig"),object_pairs_hook=unique)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("estado",type=Path)
    group=p.add_mutually_exclusive_group()
    group.add_argument("--contexto")
    group.add_argument("--nueva",type=Path)
    p.add_argument("--salida",type=Path)
    args=p.parse_args()
    state=read(args.estado)
    result={"validos":len(validate(state))}
    if args.contexto:
        result=context(state,args.contexto)
    if args.nueva:
        result=compare(state,read(args.nueva))
    text=json.dumps(result,ensure_ascii=False,indent=2)
    if args.salida:
        with args.salida.open("x",encoding="utf8") as stream:
            stream.write(text+"\n")
    else:
        print(text)
