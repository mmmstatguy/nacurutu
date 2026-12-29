"""Relaciona una conexión de la telaraña con el estado del proyecto y sus fuentes."""
import argparse
from pathlib import Path
import json
import estado

ROOT = Path(__file__).resolve().parents[2]


def navigate(graph,project,edge):
    ref=estado.read(ROOT/"telarana/modelo/referencia.json")[graph["tipo"]]
    link=ref["conexiones"][edge]
    items=estado.validate(project)
    route=[link["de"],edge,link["a"]]
    anchors=graph.get("anclas",{})
    found={}
    for code in route:
        for key in anchors.get(code,[]):
            if key not in items:
                raise ValueError("Ancla desconocida "+key)
            found.update(estado.context(project,key))
    if graph.get("proyecto")!=project["proyecto"] or graph.get("version")!=project["version"]:
        raise ValueError("Revisá la versión del grafo")
    return dict(recorrido=route,conexion=graph["conexiones"][edge],
                sin_ancla=[k for k in route if not anchors.get(k)],contexto=found)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("grafo")
    p.add_argument("estado")
    p.add_argument("conexion")
    args=p.parse_args()
    print(json.dumps(navigate(estado.read(args.grafo),estado.read(args.estado),args.conexion),
                     ensure_ascii=False,indent=2))
