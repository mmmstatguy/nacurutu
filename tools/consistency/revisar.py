"""Motor local para una codificación explícita. Escribe en una carpeta nueva."""
import argparse
import json
import sys
from pathlib import Path

sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[2]
GRAPH=ROOT/"telarana"
sys.path.insert(0,str(GRAPH/"scripts"))
import evaluar
import dibujar


def read(p):
    return p.read_text(encoding="utf-8-sig")


def validate(data):
    if data["tipo"] not in ("empirico","descriptivo"):
        raise ValueError("Fuera del alcance del modelo")
    for name,prefix,indices in (("nodos","N",range(15)),("conexiones","E",range(1,20))):
        if set(data[name])!={prefix+str(i) for i in indices}:
            raise ValueError("Codificación incompleta en "+name)
        for k,v in data[name].items():
            if v["presente"] not in ((0,1) if prefix=="N" else (0,0.5,1)):
                raise ValueError("Presencia inválida en "+k)
            if not v["presente"]:
                if v.get("estado"):
                    raise ValueError("Conexión ausente con estado en "+k)
                continue
            if prefix=="N":
                if not v.get("ubicacion","").strip():
                    raise ValueError("Falta ubicación en "+k)
                continue
            if v.get("estado") not in ("coherente","condicionada","rota") or not v.get("evidencia","").strip():
                raise ValueError("Falta estado o pasaje en "+k)
            if v["estado"]=="rota":
                refs=v.get("pasajes",[])
                if (v.get("severidad") not in ("fondo","forma") or not isinstance(refs,list)
                        or len({r.strip() for r in refs if isinstance(r,str) and r.strip()})<2):
                    raise ValueError("Falta severidad o contraste localizado en "+k)


LUGARES={"pregunta","objetivos","hipotesis","diseno","resultados","resumen","conclusiones","implicancias"}
VALORES=dict(pretension={"presente","ausente"},cierre={"prudente","excesivo","sin cierre"},
             contrafactual={"defendible","condicionado","no defendible","sin informacion","no corresponde"},
             datos={"permiten","impiden","sin informacion"},reformulacion_viable={"si","no","sin evaluar"},
             respuesta_central={"defendible","sin respuesta defendible","no evaluable"})
SUPUESTOS={"respaldado","por verificar","incumplido","sin informacion"}
CONDICION=("problema","correccion","recursos","factibilidad","criterio")
NO_REGISTRADO="Control no registrado"


class ErrorDeCodificacion(ValueError):
    """La codificación está incompleta o se contradice. No es un juicio sobre el manuscrito."""


SIN_CONTENIDO={"","-","n/a","ninguno","ninguna","no corresponde","no informado","no informada","sin informacion","sin información","a definir"}
BOOLEANOS=("pregunta_central_causal","hipotesis_explicita")
CONDICIONES=("pregunta_relevante","contribucion_defendible","objetivos_y_evidencia")


def texto(valor):
    return valor.strip() if isinstance(valor,str) and valor.strip().lower() not in SIN_CONTENIDO else ""


def booleano(d,campo,bloque):
    """Exige un booleano nativo de JSON, sin convertir textos, números ni nulos."""
    if campo not in d:
        raise ErrorDeCodificacion(f"Falta {bloque}.{campo}. Debe ser true o false")
    if not isinstance(d[campo],bool):
        raise ErrorDeCodificacion(f"{bloque}.{campo} debe ser true o false sin comillas, y trae {json.dumps(d[campo],ensure_ascii=False)}")


def exigir_condicion(b):
    """Una identificación condicionada nombra su estrategia, qué falta y cómo comprobarlo."""
    if not texto(b.get("estrategia")):
        raise ErrorDeCodificacion("Una identificación condicionada exige identificacion_causal.estrategia. "
            "Si el material no permite conocerla, registrá contrafactual «sin informacion» (no evaluable). Si muestra que no existe, «no defendible» (insuficiente)")
    pendientes=[s for s in b["supuestos"] if s["estado"]=="por verificar"]
    if not pendientes:
        raise ErrorDeCodificacion("Una identificación condicionada exige al menos un supuesto «por verificar» en identificacion_causal.supuestos")
    # En un anteproyecto, el campo condicion ya consigna la corrección y su criterio observable.
    if b.get("etapa")!="anteproyecto":
        for s in pendientes:
            for campo in ("pendiente","verificacion"):
                if not texto(s.get(campo)):
                    raise ErrorDeCodificacion(f"El supuesto «{s['supuesto']}» está por verificar y no trae {campo}. "
                        "Indicá qué falta y cómo comprobarlo, o por qué no puede comprobarse de forma directa")


def categoria(b):
    """R35. Aplica los criterios de telarana/reglas/control-causal.md en su orden."""
    if b["pretension"]=="ausente":
        exigidos=LUGARES-({"resultados","conclusiones"} if b.get("etapa")=="anteproyecto" else set())
        return "No aplicable" if exigidos<=set(b["revisados"]) else "No evaluable"
    estados={s["estado"] for s in b["supuestos"]}
    if b["contrafactual"]=="no defendible" or "incumplido" in estados or b["datos"]=="impiden":
        return "Identificación insuficiente"
    if "sin informacion" in estados|{b["contrafactual"],b["datos"]}:
        return "No evaluable"
    if b["contrafactual"]=="condicionado" or "por verificar" in estados:
        return "Identificación condicionada"
    return "Identificación defendible"


def validar_causal(b,data=None):
    if not isinstance(b,dict):
        raise ErrorDeCodificacion("identificacion_causal debe ser un objeto")
    for campo in ("revisados","ubicaciones","supuestos"):
        if not isinstance(b.get(campo),list):
            raise ErrorDeCodificacion(f"identificacion_causal.{campo} debe ser una lista")
    for campo,valores in VALORES.items():
        if b.get(campo) not in valores:
            raise ValueError("Valor inválido en identificacion_causal: "+campo)
    if b.get("etapa","manuscrito") not in ("manuscrito","anteproyecto"):
        raise ValueError("Etapa inválida en identificacion_causal")
    for campo in BOOLEANOS:
        booleano(b,campo,"identificacion_causal")
    if not set(b["ubicaciones"])<=set(b["revisados"])<=LUGARES or not texto(b.get("evidencia")):
        raise ValueError("Faltan lugares revisados o evidencia localizada en identificacion_causal")
    if any(not isinstance(s,dict) or s.get("estado") not in SUPUESTOS or not texto(s.get("supuesto")) for s in b["supuestos"]):
        raise ValueError("Supuesto sin nombre o estado")
    presente=b["pretension"]=="presente"
    if presente!=bool(b["ubicaciones"]) or presente==(b["contrafactual"]=="no corresponde") or (not presente and b["pregunta_central_causal"]):
        raise ValueError("La pretensión causal no concuerda con sus ubicaciones o su contrafactual")
    if presente and not texto(b.get("parametro")):
        raise ValueError("Falta el parámetro de interés")
    c=categoria(b)
    if c=="Identificación defendible" and (not b["supuestos"] or not texto(b.get("estrategia"))):
        raise ValueError("Una identificación defendible exige estrategia y supuestos con respaldo")
    if c=="Identificación condicionada":
        exigir_condicion(b)
    if c=="Identificación insuficiente" and b["pregunta_central_causal"] and b["respuesta_central"]!="sin respuesta defendible":
        raise ValueError("Una pregunta central causal con identificación insuficiente no tiene respuesta defendible")
    if c in ("Identificación insuficiente","Identificación condicionada") and not texto(b.get("hallazgo")):
        raise ValueError("Vinculá el control con su número D")
    if data and b["hipotesis_explicita"] and not data["nodos"]["N4"]["presente"]:
        raise ValueError("El control declara una hipótesis que N4 registra como ausente")


def viabilidad(b,c):
    """Veredicto máximo de un anteproyecto según R35."""
    if c in ("No aplicable","Identificación defendible"):
        return "viable"
    if c=="No evaluable":
        return "provisional"
    condicion=b.get("condicion")
    if condicion is None and b["reformulacion_viable"]=="no":
        return "no viable con los materiales previstos"
    if not condicion or any(not str(condicion.get(k,"")).strip() for k in CONDICION):
        raise ValueError("La condición exige "+", ".join(CONDICION))
    if b.get("acceso") not in ("disponible","plausible","expectativa"):
        raise ValueError("Distinguí acceso disponible, plausible o mera expectativa")
    if b["acceso"]=="expectativa" and b["reformulacion_viable"]!="si":
        return "no viable con los materiales previstos"
    return "viable con condiciones"


def control_causal(data):
    """Informe de R35, separado del puntaje y del eliminatorio."""
    b=data.get("identificacion_causal")
    if b is None:
        return dict(categoria=NO_REGISTRADO,dictamen_minimo=None,avisos=[])
    validar_causal(b,data)
    c=categoria(b)
    informe=dict(categoria=c,evidencia=b["evidencia"],hallazgo=b.get("hallazgo",""))
    if b.get("etapa")=="anteproyecto":
        return dict(informe,viabilidad_maxima=viabilidad(b,c),avisos=[])
    minimo={"No evaluable":"provisional","Identificación condicionada":"según consecuencia"}.get(c,"ninguno")
    if c=="Identificación insuficiente":
        minimo={"defendible":"cambios menores","no evaluable":"provisional"}.get(
            b["respuesta_central"],"replantear" if b["reformulacion_viable"]=="no" else "cambios mayores")
    avisos=[]
    if c=="Identificación insuficiente":
        estado=lambda k:data["conexiones"][k].get("estado")
        if b["hipotesis_explicita"] and estado("E5")=="coherente":
            avisos.append("R06: revisá E5, figura coherente con identificación insuficiente")
        if b["datos"]=="impiden" and estado("E6")=="coherente":
            avisos.append("Revisá E6, los datos impiden la estrategia")
        for clave,lugar in (("E18","conclusiones"),("E16","implicancias")):
            if b["cierre"]=="excesivo" and lugar in b["ubicaciones"] and estado(clave)=="coherente":
                avisos.append(f"Revisá {clave}, el texto afirma un efecto no identificado")
    return dict(informe,dictamen_minimo=minimo,avisos=avisos)


COMPONENTES=("titulo","problema","pregunta","objetivos","hipotesis","marco","estrategia","resultados","discusion","conclusiones","contribucion")


def reformulacion(d):
    """Resolución de una objeción causal cuando la reentrega pasa a ser descriptiva."""
    # Los tipos se comprueban antes de emitir cualquier juicio.
    for campo in CONDICIONES:
        booleano(d,campo,"reformulacion")
    partes=d.get("componentes")
    if not isinstance(partes,dict) or not all(isinstance(v,str) for v in partes.values()) or set(partes)!=set(COMPONENTES) or not set(partes.values())<={"coherente","causal","sin revisar","no corresponde"}:
        raise ValueError("Registrá los once componentes de la reformulación")
    if any(partes[k]=="no corresponde" for k in ("titulo","problema","pregunta","objetivos","conclusiones","contribucion")):
        raise ValueError("La reformulación debe tratar título, problema, pregunta, objetivos, conclusiones y contribución")
    if set(partes.values())<={"causal","no corresponde"}:
        return "pendiente"
    if "causal" in partes.values() or not (d["pregunta_relevante"] and d["contribucion_defendible"] and d["objetivos_y_evidencia"]):
        return "parcial"
    return "por verificar" if "sin revisar" in partes.values() else "resuelta por acotación"


def informe_causal(c):
    if c["categoria"]==NO_REGISTRADO:
        return ("# Control causal (R35)\n\n**Control no registrado.** No equivale a identificación defendible ni a ausencia de pretensiones causales. "
                "Si el trabajo afirma, pregunta o recomienda algo causal, completalo antes del dictamen.\n")
    lineas=[f"- Categoría: **{c['categoria']}**"]
    if "viabilidad_maxima" in c:
        lineas.append(f"- Viabilidad máxima: {c['viabilidad_maxima']}")
    else:
        lineas.append(f"- Dictamen mínimo por este control: {c['dictamen_minimo']}")
    lineas+=[f"- Evidencia: {c['evidencia']}"]+([f"- Hallazgo: {c['hallazgo']}"] if c["hallazgo"] else [])+["- Aviso: "+a for a in c["avisos"]]
    return "# Control causal (R35)\n\nNo modifica el puntaje ni el eliminatorio.\n\n"+"\n".join(lineas)+"\n"


def run(data,out):
    validate(data)
    causal=control_causal(data)
    model=GRAPH/"modelo/modelo-logico.json"
    ref=GRAPH/"modelo/referencia.json"
    report=evaluar.evaluar(json.loads(read(model)),data)
    # Sin el bloque opcional, los archivos históricos conservan su salida exacta.
    registrado=causal["categoria"]!=NO_REGISTRADO
    if registrado:
        report=dict(report,identificacion_causal=causal)
    out.mkdir(parents=True,exist_ok=False)
    for file,obj in [("entrada",data),("resultado",report)]:
        (out/(file+".json")).write_text(json.dumps(obj,ensure_ascii=False,indent=2),encoding="utf8")
    (out/"informe.md").write_text(evaluar.informe_md(report),encoding="utf8")
    (out/"control-causal.md").write_text(informe_causal(causal),encoding="utf8")
    nota=f"Identificación causal (R35), fuera del puntaje: {causal['categoria']}." if registrado else None
    dibujar.main(str(ref),data["tipo"],str(out/"entrada.json"),str(out/"telarana.html"),str(model),nota)
    return report


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("tesis",type=Path)
    p.add_argument("destino",type=Path)
    a=p.parse_args()
    try:
        informe=run(json.loads(read(a.tesis)),a.destino)
    except ErrorDeCodificacion as error:
        sys.exit(f"Error de codificación, no es un juicio sobre el trabajo: {error}")
    print(informe["veredicto"])
    print("Identificación causal (R35):",informe.get("identificacion_causal",{}).get("categoria",NO_REGISTRADO))
