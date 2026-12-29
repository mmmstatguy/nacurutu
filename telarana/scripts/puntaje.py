"""Puntaje de consistencia de una tesis frente a la referencia de su tipo."""
import statistics
EDGES = [f"E{i}" for i in range(1, 20)]
TRAMOS = {"Apertura (pregunta y marco)": ["E1", "E2", "E3", "E4"],
          "Diseño (método)": ["E5", "E6"],
          "Resultados": ["E7", "E8", "E9", "E10", "E11"],
          "Discusión": ["E12", "E13", "E14", "E16", "E17"],
          "Cierre": ["E15", "E18", "E19"]}
Q = {"coherente": 1.0, "condicionada": 0.5, "rota": 0.0}

def pesos(ref_tipo):
    w = {}
    for e, c in ref_tipo["conexiones"].items():
        w[e] = max(c["proporcion"], 0.8) if c["clase"] == "exigida en tesis" else c["proporcion"]
    return w

def calidad_tesis(t):
    return {e: (Q.get(t["conexiones"].get(e, {}).get("estado", "coherente"), 1.0) if t["conexiones"].get(e, {}).get("presente", 0) else 0.0) for e in EDGES}

def score(w, q, edges=EDGES):
    den = sum(w[e] for e in edges)
    return 100 * sum(w[e] * q[e] for e in edges) / den if den else 0

def evaluar(ref_tipo, tesis, art):
    w = pesos(ref_tipo); q = calidad_tesis(tesis)
    s = score(w, q)
    tramos = {n: round(score(w, q, es)) for n, es in TRAMOS.items()}
    mn, md, mx = min(art), statistics.median(art), max(art)
    if s >= md: veredicto, color = "A la altura de lo publicado", "#3B6D11"
    elif s >= mn: veredicto, color = "Dentro del rango publicado, mejorable", "#BA7517"
    else: veredicto, color = "Por debajo de lo publicado: revisar las conexiones en rojo", "#E24B4A"
    rotas_ess = [e for e in EDGES if tesis["conexiones"].get(e, {}).get("estado") == "rota" and ref_tipo["conexiones"][e]["clase"] in ("esencial", "exigida en tesis")]
    return {"puntaje": round(s), "veredicto": veredicto, "color": color, "tramos": tramos,
            "articulos": {"min": round(mn), "mediana": round(md), "max": round(mx), "todos": art},
            "rotas_esenciales": rotas_ess}

def estructura(ref_tipo, tesis):
    w = pesos(ref_tipo)
    q = {e: 1.0 if tesis["conexiones"].get(e, {}).get("presente", 0) else 0.0 for e in EDGES}
    return round(score(w, q))
