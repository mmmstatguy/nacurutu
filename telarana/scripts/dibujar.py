"""Dibuja la telaraña argumental: referencia por tipo y, opcionalmente, una tesis superpuesta.

Uso: python dibujar.py referencia.json empirico [tesis.json] salida.html
"""
from pathlib import Path
import json, math, sys, html, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from puntaje import evaluar, estructura
import evaluar as prueba_mod

NOMBRES = {
    "N0": "Núcleo", "N1": "Motivación", "N2": "Vacío y contribución", "N3": "Marco o mecanismo",
    "N4": "Hipótesis", "N5": "Datos", "N6": "Estrategia", "N7": "Resultado principal",
    "N8": "Robustez", "N9": "Heterogeneidad", "N10": "Contraste con literatura",
    "N11": "Limitaciones", "N12": "Implicancias", "N13": "Conclusión", "N14": "Preguntas abiertas",
}
SECCION = {"N1": "Introducción", "N2": "Introducción", "N3": "Marco", "N4": "Marco",
           "N5": "Datos y método", "N6": "Datos y método", "N7": "Resultados", "N8": "Resultados",
           "N9": "Resultados", "N10": "Discusión", "N11": "Discusión", "N12": "Discusión",
           "N13": "Conclusión", "N14": "Conclusión"}
COLOR_SECCION = {"Introducción": "#534AB7", "Marco": "#0F6E56", "Datos y método": "#185FA5",
                 "Resultados": "#993C1D", "Discusión": "#993556", "Conclusión": "#5F5E5A"}
SIGNIFICADO = {
    "E1": "la motivación justifica la pregunta", "E2": "el vacío delimita la pregunta",
    "E3": "el marco genera las hipótesis", "E4": "las hipótesis responden a la pregunta",
    "E5": "el método se elige para contrastar las hipótesis", "E6": "los datos permiten el método",
    "E7": "el resultado sale del método", "E8": "el resultado se evalúa contra la hipótesis",
    "E9": "el resultado se interpreta con el marco", "E10": "la robustez sostiene el resultado",
    "E11": "la heterogeneidad vuelve al mecanismo", "E12": "el resultado se compara con la literatura",
    "E13": "la discusión retoma la contribución", "E14": "las limitaciones salen del método",
    "E15": "las limitaciones condicionan la conclusión", "E16": "las implicancias salen del resultado",
    "E17": "las limitaciones acotan las implicancias", "E18": "la conclusión responde la pregunta",
    "E19": "el cierre declara lo abierto",
}
TIPO_NOMBRE = {"empirico": "empíricos", "descriptivo": "descriptivos"}
W, H, CX, CY, R = 760, 720, 380, 360, 270

def posiciones():
    orden = [f"N{i}" for i in range(1, 15)]
    pos, ang = {"N0": (CX, CY)}, -90.0
    previa = None
    for n in orden:
        if previa and SECCION[n] != SECCION[previa]:
            ang += 8
        pos[n] = (CX + R * math.cos(math.radians(ang)), CY + R * math.sin(math.radians(ang)))
        ang += 21
        previa = n
    return pos

def curva(a, b, pos):
    (x1, y1), (x2, y2) = pos[a], pos[b]
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    cx, cy = mx + (CX - mx) * 0.45, my + (CY - my) * 0.45
    return f"M{x1:.1f},{y1:.1f} Q{cx:.1f},{cy:.1f} {x2:.1f},{y2:.1f}"

def estilo_referencia(c):
    p = c["proporcion"]
    if c["clase"] == "esencial":
        return f'stroke="#444441" stroke-width="{1.5 + 3 * p:.1f}" opacity="0.85"'
    if c["clase"] == "exigida en tesis":
        return 'stroke="#534AB7" stroke-width="2.5" stroke-dasharray="8 3" opacity="0.9"'
    if c["clase"] == "habitual":
        return f'stroke="#888780" stroke-width="{1 + 2 * p:.1f}" opacity="0.7"'
    return 'stroke="#B4B2A9" stroke-width="1" stroke-dasharray="4 4" opacity="0.6"'

ESTADO = {"coherente": "#3B6D11", "condicionada": "#BA7517", "rota": "#E24B4A"}

def estilo_tesis(ref, obs):
    if obs and obs.get("presente"):
        col = ESTADO.get(obs.get("estado", "coherente"), "#3B6D11")
        return f'stroke="{col}" stroke-width="3.5" opacity="0.95"', obs.get("estado", "coherente")
    if ref["clase"] in ("esencial", "exigida en tesis"):
        return 'stroke="#E24B4A" stroke-width="2" stroke-dasharray="6 5" opacity="0.8"', "falta (esencial)" if ref["clase"] == "esencial" else "falta (exigida en tesis)"
    if ref["clase"] == "habitual":
        return 'stroke="#888780" stroke-width="1.5" stroke-dasharray="6 5" opacity="0.6"', "falta (habitual)"
    return 'stroke="#D3D1C7" stroke-width="1" stroke-dasharray="3 5" opacity="0.5"', "ausente (opcional)"

def svg_grafo(ref, tesis, pos, sufijo):
    lineas, info = [], {}
    for k, c in ref["conexiones"].items():
        if tesis:
            obs = tesis["conexiones"].get(k, {})
            st, etiqueta = estilo_tesis(c, obs)
            detalle = obs.get("evidencia", "")
        else:
            st, etiqueta, detalle = estilo_referencia(c), c["clase"], ""
        info[k + sufijo] = {"titulo": f"{k} · {NOMBRES[c['de']]} → {NOMBRES[c['a']]}", "sig": SIGNIFICADO[k],
                   "ref": f"En los artículos: {c.get('clase_articulos', c['clase'])} ({int(round(c['proporcion'] * 100))} %)" + (f"<br>Norma de tesis: {c['norma_tesis']}" if c.get('norma_tesis') else ""),
                   "estado": etiqueta if tesis else "", "detalle": detalle}
        lineas.append(f'<path d="{curva(c["de"], c["a"], pos)}" fill="none" {st} class="e" tabindex="0" role="button" aria-label="{k + sufijo}" data-k="{k + sufijo}"/>')
    nodos = []
    for n, (x, y) in pos.items():
        ausente = tesis and not tesis["nodos"].get(n, {}).get("presente", 0)
        color = "#26215C" if n == "N0" else COLOR_SECCION[SECCION[n]]
        r = 34 if n == "N0" else 9
        relleno = "#fff" if ausente else color
        dash = ' stroke-dasharray="3 3"' if ausente else ""
        nodos.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{relleno}" stroke="{color}" stroke-width="2"{dash}/>')
        if n == "N0":
            nombre = tesis.get("nucleo_corto", "Núcleo") if tesis else "Núcleo"
            partes = nombre.split(" ", 1) if len(nombre) > 10 and " " in nombre else [nombre]
            for i, parte in enumerate(partes):
                dy = 4 + (i - (len(partes) - 1) / 2) * 14
                nodos.append(f'<text x="{x:.1f}" y="{y + dy:.1f}" text-anchor="middle" fill="#fff" font-size="11">{html.escape(parte)}</text>')
        else:
            dx, dy = x - CX, y - CY
            d = math.hypot(dx, dy)
            tx, ty = x + dx / d * 18, y + dy / d * 18
            anchor = "start" if dx > 20 else "end" if dx < -20 else "middle"
            nodos.append(f'<text x="{tx:.1f}" y="{ty + 4:.1f}" text-anchor="{anchor}" font-size="12" fill="{color}">{NOMBRES[n]}</text>')
    svg = (f'<svg viewBox="0 0 {W} {H}" style="width:100%;max-width:{W}px" role="img">'
           + "".join(lineas) + "".join(nodos) + "</svg>")
    return svg, info

def leyenda(items):
    return "".join(f'<span><svg width="30" height="10"><line x1="0" y1="5" x2="30" y2="5" stroke="{c}" stroke-width="3" stroke-dasharray="{d}"/></svg> {t}</span>' for c, d, t in items)

def lista_pendientes(ref, tesis):
    filas = []
    orden = {"rota": 0, "falta (esencial)": 1, "falta (exigida en tesis)": 1, "condicionada": 2, "falta (habitual)": 3}
    for k, c in ref["conexiones"].items():
        obs = tesis["conexiones"].get(k, {})
        _, etiqueta = estilo_tesis(c, obs)
        if etiqueta in orden:
            txt = f"<b>{NOMBRES[c['de']]} → {NOMBRES[c['a']]}</b>: {SIGNIFICADO[k]}"
            if obs.get("evidencia"):
                txt += f" — {html.escape(obs['evidencia'])}"
            filas.append((orden[etiqueta], etiqueta, txt))
    for n in NOMBRES:
        if not tesis["nodos"].get(n, {}).get("presente", 0) and ref["nodos"][n]["clase"] == "esencial":
            filas.append((1, "falta (esencial)", f"<b>Falta la pieza {NOMBRES[n]}</b>"))
    filas.sort()
    color = {"rota": "#E24B4A", "falta (esencial)": "#E24B4A", "falta (exigida en tesis)": "#E24B4A", "condicionada": "#BA7517", "falta (habitual)": "#888780"}
    return "".join(f'<li><span style="color:{color[e]};font-weight:500">{e}</span> · {t}</li>' for _, e, t in filas) or "<li>No faltan conexiones esenciales ni hay conexiones rotas.</li>"

def tarjeta_puntaje(ev, estr, tipo):
    a = ev["articulos"]; s = ev["puntaje"]
    def x(v): return max(0, min(100, v))
    barra = (f'<div style="position:relative;height:28px;margin:8px 0 4px;background:#F1EFE8;border-radius:4px">'
             f'<div style="position:absolute;left:{x(a["min"])}%;width:{x(a["max"]) - x(a["min"])}%;top:0;bottom:0;background:#D3D1C7;border-radius:4px"></div>'
             f'<div style="position:absolute;left:{x(a["mediana"])}%;top:-3px;bottom:-3px;width:2px;background:#5F5E5A"></div>'
             f'<div style="position:absolute;left:calc({x(estr)}% - 7px);top:7px;width:12px;height:12px;border-radius:50%;border:2px solid {ev["color"]};background:#fff" title="Estructura"></div>'
             f'<div style="position:absolute;left:calc({x(s)}% - 8px);top:6px;width:16px;height:16px;border-radius:50%;background:{ev["color"]}" title="Consistencia"></div></div>'
             f'<div style="display:flex;justify-content:space-between;font-size:12px;color:#5F5E5A"><span>0</span><span>Gris: rango de los artículos {TIPO_NOMBRE.get(tipo, tipo)} publicados ({a["min"]}–{a["max"]}, mediana {a["mediana"]})</span><span>100</span></div>')
    tramos = "".join(f'<div style="display:flex;align-items:center;gap:8px;font-size:13px;margin:3px 0"><span style="width:190px">{n}</span>'
                     f'<div style="flex:1;height:10px;background:#F1EFE8;border-radius:5px"><div style="width:{v}%;height:10px;border-radius:5px;background:{"#3B6D11" if v >= 75 else "#BA7517" if v >= 50 else "#E24B4A"}"></div></div>'
                     f'<span style="width:34px;text-align:right">{v}</span></div>' for n, v in ev["tramos"].items())
    rotas = (f'<p style="font-size:13px;color:#A32D2D;margin:8px 0 0">Conexiones esenciales rotas: {"; ".join(SIGNIFICADO[e] for e in ev["rotas_esenciales"])}. Mientras estén rotas, la tesis no cumple los requisitos de coherencia aunque el puntaje esté dentro del rango.</p>' if ev["rotas_esenciales"] else "")
    return (f'<div style="border:1px solid #D3D1C7;border-radius:12px;padding:16px;margin:12px 0;display:flex;gap:24px;flex-wrap:wrap">'
            f'<div style="flex:0 0 220px"><div style="font-size:13px;color:#5F5E5A">Puntaje de consistencia</div>'
            f'<div style="font-size:44px;font-weight:500;color:{ev["color"]};line-height:1.1">{ev["puntaje"]}<span style="font-size:18px;color:#5F5E5A">/100</span></div>'
            f'<div style="font-size:14px;font-weight:500;color:{ev["color"]}">{ev["veredicto"]}</div>'
            f'<div style="font-size:12px;color:#5F5E5A;margin-top:6px">Estructura (solo presencia): {estr}/100</div></div>'
            f'<div style="flex:1 1 380px"><div style="font-size:13px;color:#5F5E5A">Dónde se ubica (círculo lleno: consistencia; círculo vacío: estructura)</div>{barra}'
            f'<div style="font-size:13px;color:#5F5E5A;margin-top:12px">Consistencia por tramo</div>{tramos}{rotas}'
            f'<p style="font-size:12px;color:#888780;margin:8px 0 0">Cada conexión pesa según su frecuencia en los artículos del tipo (las exigidas en tesis pesan como esenciales). Coherente suma 1, condicionada 0,5, rota o ausente 0. Los artículos se puntúan solo por presencia: la comparación directa es con la estructura.</p></div></div>')

TRAMO = {"E1": "Apertura", "E2": "Apertura", "E3": "Apertura", "E4": "Apertura", "E5": "Diseño", "E6": "Diseño",
         "E7": "Resultados", "E8": "Resultados", "E9": "Resultados", "E10": "Resultados", "E11": "Resultados",
         "E12": "Discusión", "E13": "Discusión", "E14": "Discusión", "E16": "Discusión", "E17": "Discusión",
         "E15": "Cierre", "E18": "Cierre", "E19": "Cierre"}

def elim_html(r):
    el = r["eliminatorio"]
    if not el["pasa"]:
        return ('<div style="background:#FCEBEB;border:1px solid #E24B4A;border-radius:8px;padding:8px 10px;margin:6px 0">'
                '<div style="font-size:14px;font-weight:600;color:#A32D2D">✗ No pasa el test eliminatorio</div>'
                '<div style="font-size:12px;color:#791F1F;margin-top:2px">' + ('Falla al menos una regla bloqueante. ' if el["fallan"] else 'Se acumulan condiciones en la cadena central con una conexión rota en la lectura de resultados. ') +
                f'El puntaje no lo compensa: no cumple con {r["puntaje"]} ni con 99.</div></div>')
    cond = bool(el["condicionadas"])
    return (f'<div style="background:{"#FAEEDA" if cond else "#EAF3DE"};border:1px solid {"#BA7517" if cond else "#3B6D11"};border-radius:8px;padding:8px 10px;margin:6px 0">'
            f'<div style="font-size:14px;font-weight:600;color:{"#854F0B" if cond else "#27500A"}">✓ Pasa el test eliminatorio{" con condiciones" if cond else ""}</div>'
            + ('<div style="font-size:12px;color:#633806;margin-top:2px">Ninguna regla bloqueante falla, pero alguna vale solo con una condición que la tesis no declara.</div>' if cond else "")
            + '</div>')

def tarjeta_prueba(r):
    color = {"Cumple": "#3B6D11", "Cumple con ajustes": "#BA7517", "Incompleta: pasa el eliminatorio, pero el puntaje es bajo": "#BA7517"}.get(r["veredicto"], "#E24B4A")
    ap = [x for x in r["pruebas"] if x["resultado"] != "no aplica"]
    tr = {}
    for x in ap:
        e = x["exige"].get("conexion")
        if e:
            tr.setdefault(TRAMO[e], []).append({"pasa": 1, "condicionada": .5, "falla": 0}[x["resultado"]])
    orden_t = ["Apertura", "Diseño", "Resultados", "Discusión", "Cierre"]
    barras = "".join(
        f'<div style="display:flex;align-items:center;gap:8px;font-size:13px;margin:3px 0"><span style="width:110px">{n}</span>'
        f'<div style="flex:1;height:10px;background:#F1EFE8;border-radius:5px"><div style="width:{round(100*sum(v)/len(v))}%;height:10px;border-radius:5px;background:{"#3B6D11" if sum(v)/len(v) >= .85 else "#BA7517" if sum(v)/len(v) >= .6 else "#E24B4A"}"></div></div>'
        f'<span style="width:34px;text-align:right">{round(100*sum(v)/len(v))}</span></div>' for n in orden_t if (v := tr.get(n)))
    fallas = [x for x in ap if x["resultado"] == "falla"]
    fallas.sort(key=lambda x: {"bloqueante": 0, "esencial": 1, "habitual": 2}[x["severidad"]])
    lista = "".join(f'<li><b style="color:{"#A32D2D" if x["severidad"] == "bloqueante" else "#5F5E5A"}">{x["severidad"]}</b> · {x["texto"]}</li>' for x in fallas)
    return (f'<div style="border:1px solid #D3D1C7;border-radius:12px;padding:16px;margin:12px 0;display:flex;gap:24px;flex-wrap:wrap">'
            f'<div style="flex:0 0 240px"><div style="font-size:13px;color:#5F5E5A">Prueba de consistencia</div>'
            f'<div style="font-size:20px;font-weight:500;color:{color};margin:4px 0">{r["veredicto"]}</div>'
            + elim_html(r) +
            f'<div style="font-size:40px;font-weight:500;color:{color};line-height:1.1;margin-top:8px">{r["puntaje"]}<span style="font-size:16px;color:#5F5E5A">/100</span></div>'
            f'<div style="font-size:13px;color:#2C2C2A;margin-top:2px">Estructura <b>{r["estructura"]}</b> · Coherencia <b>{r["coherencia"]}</b></div>'
            f'<div style="font-size:11px;color:#888780">estructura: las piezas están · coherencia: las piezas se conectan</div>'
            f'<div style="font-size:13px;color:#5F5E5A;margin-top:6px">{r["conteo"]["pasa"]} reglas pasan · {r["conteo"]["condicionada"]} condicionadas · {r["conteo"]["falla"]} fallan</div></div>'
            f'<div style="flex:1 1 380px"><div style="font-size:13px;color:#5F5E5A">Cumplimiento por tramo</div>{barras}'
            + (f'<div style="font-size:13px;color:#5F5E5A;margin-top:12px">Reglas que fallan</div><ul style="margin:4px 0;padding-left:18px;font-size:13px">{lista}</ul>' if fallas else "")
            + '<p style="font-size:12px;color:#888780;margin:8px 0 0">Reglas del modelo lógico de referencia: universales (todos los artículos), por tipo de trabajo y norma de tesis. El test eliminatorio son las reglas bloqueantes: si una falla, la tesis no cumple, cualquiera sea el puntaje.</p></div></div>')

def main(ref_path, tipo, tesis_path, salida, modelo_path=None, nota=None):
    ref = json.loads(Path(ref_path).read_text(encoding="utf-8-sig"))[tipo]
    tesis = json.loads(Path(tesis_path).read_text(encoding="utf-8-sig")) if tesis_path else None
    pos = posiciones()
    svg_ref, info = svg_grafo(ref, None, pos, "r")
    ley_ref = leyenda([("#444441", "", "esencial (≥ 80 % de los artículos)"), ("#888780", "", "habitual (50–79 %)"), ("#534AB7", "8 3", "exigida en tesis"), ("#B4B2A9", "4 4", "opcional")])
    secs = "".join(f'<span><svg width="12" height="12"><circle cx="6" cy="6" r="5" fill="{c}"/></svg> {s}</span>' for s, c in COLOR_SECCION.items())
    bloque_ref = f'<div class="col"><h2>Referencia: trabajos {TIPO_NOMBRE.get(tipo, tipo)} ({ref["n_articulos"]} artículos)</h2><div class="ley">{ley_ref}</div>{svg_ref}</div>'
    if tesis:
        svg_t, info_t = svg_grafo(ref, tesis, pos, "t")
        info.update(info_t)
        ley_t = leyenda([("#3B6D11", "", "coherente"), ("#BA7517", "", "condicionada"), ("#E24B4A", "", "rota"), ("#E24B4A", "6 5", "falta (esencial o exigida)"), ("#888780", "6 5", "falta (habitual)")])
        titulo = f"{tesis.get('titulo_corto', 'Tesis')}: telaraña ideal frente a la de la tesis"
        if modelo_path:
            tarjeta = tarjeta_prueba(prueba_mod.evaluar(json.loads(Path(modelo_path).read_text(encoding="utf-8-sig")), {**tesis, "tipo": tipo}))
        else:
            ev = evaluar(ref, tesis, ref["puntajes_articulos"]) if ref.get("puntajes_articulos") else None
            tarjeta = tarjeta_puntaje(ev, estructura(ref, tesis), tipo) if ev else ""
        if nota:
            tarjeta += f'<p><strong>{html.escape(nota)}</strong></p>'
        cuerpo = (tarjeta + f'<div class="wrap">{bloque_ref}<div class="col"><h2>{html.escape(tesis.get("titulo_corto", "Tesis"))}</h2><div class="ley">{ley_t}</div>{svg_t}</div></div>'
                  f'<h2>Qué falta o está roto</h2><ol>{lista_pendientes(ref, tesis)}</ol>')
    else:
        titulo = f"Telaraña de referencia: trabajos {TIPO_NOMBRE.get(tipo, tipo)}"
        cuerpo = f'<div class="wrap">{bloque_ref}</div>'
    payload = json.dumps(info, ensure_ascii=False).replace("<", "\\u003c")
    doc = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>{html.escape(titulo)}</title>
<style>body{{font-family:system-ui,sans-serif;margin:24px;color:#2C2C2A;background:#fff}}h1{{font-size:20px;font-weight:500}}h2{{font-size:16px;font-weight:500}}
.ley span{{margin-right:14px;font-size:12px;white-space:nowrap}}.wrap{{display:flex;gap:16px;flex-wrap:wrap}}.col{{flex:1 1 480px;min-width:min(100%,420px)}}
#panel{{white-space:pre-line;font-size:14px;line-height:1.5;border:1px solid #D3D1C7;border-radius:8px;padding:12px;margin:12px 0}}li{{margin:4px 0;font-size:14px}}
.e{{cursor:pointer}}.e:hover{{stroke-width:6}}</style></head><body>
<h1>{html.escape(titulo)}</h1><div class="ley">{secs}</div>
<div id="panel" aria-live="polite">Tocá una conexión para ver qué vincula y cómo está.</div>{cuerpo}
<script>const I={payload};
document.querySelectorAll('.e').forEach(e=>{{
function show(){{const d=I[e.dataset.k];
document.getElementById('panel').textContent=[d.titulo,d.sig,d.ref.replaceAll('<br>',' '),d.estado,d.detalle].filter(Boolean).join('\\n');}}
e.addEventListener('click',show);
e.addEventListener('keydown',ev=>{{if(ev.key==='Enter'||ev.key===' '){{ev.preventDefault();show();}}}});
}});</script>
</body></html>"""
    Path(salida).write_text(doc, encoding="utf-8")
    print("escrito", salida)

if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 3:
        main(a[0], a[1], None, a[2])
    else:
        main(a[0], a[1], a[2], a[3], a[4] if len(a) > 4 else None)
