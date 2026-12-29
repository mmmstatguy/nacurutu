"""Somete una tesis codificada a la prueba de consistencia del modelo lógico de referencia.

Uso: python evaluar.py modelo-logico.json tesis.json [carpeta_salida]
La tesis debe estar codificada con el libro de códigos (nodos, conexiones con estado) e incluir "tipo".
Escribe <id>_prueba.json y <id>_prueba.md en la carpeta de salida.
"""
import json, sys, os

VALOR = {"pasa": 1.0, "condicionada": 0.5, "falla": 0.0}

def es_rota_de_forma(t, e):
    c = t["conexiones"].get(e, {})
    return bool(float(c.get("presente", 0))) and c.get("estado") == "rota" and c.get("severidad") == "forma"

def estado_conexion(t, e, bloqueante=False):
    """En una regla bloqueante, una rota de forma cuenta como condicionada: solo una rota de fondo (o sin
    severidad, que el libro manda tratar como de fondo) hace fallar el eliminatorio (reglas-de-estado.md)."""
    c = t["conexiones"].get(e, {})
    if not float(c.get("presente", 0)):
        return "falla", "ausente"
    est = c.get("estado", "coherente")
    if bloqueante and es_rota_de_forma(t, e):
        return "condicionada", "rota de forma"
    if not bloqueante and est == "rota":
        # Fuera del eliminatorio, una rota no se gradúa: cuenta como condicionante (versión 4 de la telaraña).
        return "condicionada", "rota (no eliminatoria)"
    return {"coherente": "pasa", "condicionada": "condicionada", "rota": "falla"}[est], est

def nodo_presente(t, n):
    return int(t["nodos"].get(n, {}).get("presente", 0)) == 1

def evaluar(modelo, t):
    tipo = t["tipo"]; res = []
    for r in modelo["reglas"]:
        if r["aplica_a"] not in ("todos", tipo):
            continue
        if r.get("si") and not nodo_presente(t, r["si"]["nodo"]):
            res.append({**r, "resultado": "no aplica", "detalle": f"no hay {r['si']['nodo']}"}); continue
        ex = r["exige"]
        if "nodo" in ex:
            ok = nodo_presente(t, ex["nodo"])
            res.append({**r, "resultado": "pasa" if ok else "falla", "detalle": "presente" if ok else "ausente"})
        elif "conexion" in ex:
            v, est = estado_conexion(t, ex["conexion"], r["severidad"] == "bloqueante")
            ev = t["conexiones"].get(ex["conexion"], {}).get("evidencia", "")
            res.append({**r, "resultado": v, "detalle": est, "evidencia": ev})
        elif "cadena" in ex:
            partes = []
            for e in ex["cadena"]:
                if e == "E8" and not nodo_presente(t, "N4"):
                    continue
                partes.append((e,) + estado_conexion(t, e, True))
            peor = min((VALOR[p[1]] for p in partes), default=1.0)
            v = {1.0: "pasa", 0.5: "condicionada", 0.0: "falla"}[peor]
            res.append({**r, "resultado": v, "detalle": ", ".join(f"{e}: {est}" for e, _, est in partes)})
    w = modelo["pesos"]
    aplicables = [x for x in res if x["resultado"] != "no aplica"]
    den = sum(w[x["severidad"]] for x in aplicables)
    puntaje = round(100 * sum(w[x["severidad"]] * VALOR[x["resultado"]] for x in aplicables) / den) if den else 0
    bloq_falla = [x for x in aplicables if x["severidad"] == "bloqueante" and x["resultado"] == "falla"]
    bloq_cond = [x for x in aplicables if x["severidad"] == "bloqueante" and x["resultado"] == "condicionada"]
    # R31 (reglas 1.4): acumulación en la cadena central. Dos o más condicionadas en E7, E8 o E18
    # más una rota en E8, E9 o E16 (de fondo o de forma) equivalen a una bloqueante que falla.
    # Una rota de forma en E7 o E18 cuenta como condicionada de la cadena; en E8 es la rota de lectura
    # y no se cuenta dos veces.
    def est(e):
        c = t["conexiones"].get(e, {})
        return c.get("estado", "coherente") if float(c.get("presente", 0)) else "ausente"
    cond_central = [e for e in ("E7", "E8", "E18") if est(e) == "condicionada" or (e != "E8" and es_rota_de_forma(t, e))]
    rotas_lect = [e for e in ("E8", "E9", "E16") if est(e) == "rota"]
    acumulacion = len(cond_central) >= 2 and bool(rotas_lect)
    def sub(xs):
        d = sum(w[x["severidad"]] for x in xs)
        return round(100 * sum(w[x["severidad"]] * VALOR[x["resultado"]] for x in xs) / d) if d else None
    estructura = sub([x for x in aplicables if "nodo" in x["exige"]])
    coherencia = sub([x for x in aplicables if "nodo" not in x["exige"]])
    # Solo el eliminatorio decide «No cumple». Si pasa y el puntaje queda bajo 70, el texto está
    # incompleto (faltan piezas o conexiones), no incoherente: se rotula aparte para que no se lea
    # como un eliminatorio que falla (regresión v8, N12 y N14).
    if bloq_falla or acumulacion:
        veredicto = "No cumple los requisitos de coherencia"
    elif puntaje >= 85 and not bloq_cond:
        veredicto = "Cumple"
    elif puntaje >= 70:
        veredicto = "Cumple con ajustes"
    else:
        veredicto = "Incompleta: pasa el eliminatorio, pero el puntaje es bajo"
    eliminatorio = {"pasa": not (bloq_falla or acumulacion), "fallan": [x["id"] for x in bloq_falla], "condicionadas": [x["id"] for x in bloq_cond],
                    "acumulacion": {"condicionadas": cond_central, "rotas": rotas_lect} if acumulacion else None}
    conteo = {k: sum(1 for x in aplicables if x["resultado"] == k) for k in ("pasa", "condicionada", "falla")}
    return {"tesis": t.get("titulo_corto", t.get("id", "")), "tipo": tipo, "veredicto": veredicto, "puntaje": puntaje,
            "eliminatorio": eliminatorio, "estructura": estructura, "coherencia": coherencia, "conteo": conteo, "bloqueantes_que_fallan": [x["id"] for x in bloq_falla], "pruebas": res}

def textos_bloq(r, res="falla"):
    return [x["texto"].rstrip(".") for x in r["pruebas"] if x["severidad"] == "bloqueante" and x["resultado"] == res]

def informe_md(r):
    L = [f"# Prueba de consistencia: {r['tesis']}", "",
         f"**Veredicto: {r['veredicto']}.**", "",
         ("**Test eliminatorio: NO PASA.** " + ("Fallan reglas bloqueantes: " + "; ".join(textos_bloq(r)) + ". " if textos_bloq(r) else "")
          + (f"Acumulación en la cadena central (R31): {', '.join(r['eliminatorio']['acumulacion']['condicionadas'])} condicionadas y {', '.join(r['eliminatorio']['acumulacion']['rotas'])} rota; juntas equivalen a una bloqueante que falla. " if r["eliminatorio"].get("acumulacion") else "")
          + f"Con el eliminatorio sin pasar, la tesis no cumple con {r['puntaje']} ni con 99: el puntaje no compensa una regla bloqueante."
          if not r["eliminatorio"]["pasa"] else
          "**Test eliminatorio: pasa**" + (", con condiciones en: " + "; ".join(textos_bloq(r, "condicionada")) + "." if r["eliminatorio"]["condicionadas"] else ".")), "",
         f"Puntaje global {r['puntaje']}/100, que combina estructura {r['estructura']}/100 (las piezas están) y coherencia {r['coherencia']}/100 (las piezas se conectan). "
         f"Tipo de trabajo: {r['tipo']} · {r['conteo']['pasa']} reglas pasan, {r['conteo']['condicionada']} condicionadas, {r['conteo']['falla']} fallan.", ""]
    orden = {"falla": 0, "condicionada": 1, "pasa": 2, "no aplica": 3}
    sev = {"bloqueante": 0, "esencial": 1, "habitual": 2}
    L += ["| Resultado | Severidad | Regla | Capa | Fundamento | Evidencia en la tesis |", "|---|---|---|---|---|---|"]
    for x in sorted(r["pruebas"], key=lambda x: (orden[x["resultado"]], sev[x["severidad"]])):
        f = x["fundamento"]
        if f["fuente"] == "artículos":
            st = f.get("todos") or f.get("frecuencia") or {}
            fund = f"{int(round(st['p']*100))} % de {st['n']} artículos (IC {st['ic95'][0]}–{st['ic95'][1]})" if st.get("p") is not None else "artículos"
            if "p_por_tipo" in f: fund = "presente en " + ", ".join(f"{int(round(v*100))} % ({k})" for k, v in f["p_por_tipo"].items())
        elif f["fuente"] == "norma de tesis":
            fund = f"norma de tesis: {f['motivo']}"
        else:
            fund = f.get("motivo", "")
        ev = (x.get("evidencia") or x.get("detalle") or "").replace("|", "/").replace("\n", " ")
        L.append(f"| {x['resultado']} | {x['severidad']} | {x['texto']} | {x['capa']} | {fund} | {ev[:300]} |")
    return "\n".join(L)

if __name__ == "__main__":
    modelo = json.load(open(sys.argv[1], encoding="utf-8")); t = json.load(open(sys.argv[2], encoding="utf-8"))
    out = sys.argv[3] if len(sys.argv) > 3 else "."
    os.makedirs(out, exist_ok=True)
    r = evaluar(modelo, t)
    base = os.path.join(out, os.path.splitext(os.path.basename(sys.argv[2]))[0] + "_prueba")
    json.dump(r, open(base + ".json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(base + ".md", "w", encoding="utf-8").write(informe_md(r))
    print(r["veredicto"], r["puntaje"], r["conteo"], r["bloqueantes_que_fallan"])
