"""Localiza patrones de escritura en DOCX o texto UTF-8. No califica la prosa."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import re
from xml.etree import ElementTree as ET
from zipfile import ZipFile, BadZipFile

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
ORDINAL = re.compile(r"^(?:en (?:primer|segundo|tercer) lugar|(?:la|el) (?:primer[oa]?|segund[oa]|tercer[oa]?)|primero|segundo|tercero|finalmente)\b", re.I)


def paragraphs(path):
    """Entrega ubicación en el cuerpo original, sección y texto."""
    section = ""
    if path.suffix.lower() == ".docx":
        with ZipFile(path) as archive:
            body = ET.fromstring(archive.read("word/document.xml")).find(W+"body")
        if body is None:
            raise ValueError("Falta el cuerpo del documento")
        for i, p in enumerate(body.findall(W+"p"), 1):
            text = "".join(n.text or "" for n in p.iter(W+"t")).strip()
            style = p.find(f"{W}pPr/{W}pStyle")
            name = style.get(W+"val", "") if style is not None else ""
            if re.match(r"(heading|t[ií]tulo|titulo)\s*\d", name, re.I):
                section = text
            elif text:
                yield i, section, text
    elif path.suffix.lower() in {".txt", ".md"}:
        lines = path.read_text(encoding="utf-8-sig").splitlines()
        block = []
        for i, line in enumerate(lines + [""], 1):
            heading = re.match(r"^#{1,6}\s+(.+)", line)
            if heading or not line.strip():
                if block:
                    yield i-len(block), section, " ".join(block)
                    block = []
                if heading:
                    section = heading[1].strip()
            else:
                block.append(line.strip())
    else:
        raise ValueError("Usá .docx, .txt o .md")


def diagnose(path, limit=20, detail=False):
    groups = defaultdict(list)
    candidates = []
    lengths = []
    detail_rows = []
    counts = Counter()
    previous = None
    ordinal_run = []

    def flag(kind, locations, sample):
        counts[kind] += 1
        if len(candidates) < limit:
            candidates.append(dict(tipo=kind, ubicaciones=locations[:6],
                                   cantidad=len(locations), muestra=sample[:90]))

    def close_run():
        if len(ordinal_run) >= 2:
            flag("enumeración", ordinal_run, "")
        ordinal_run.clear()

    for number, section, text in paragraphs(path):
        text = " ".join(text.split())
        location = [number, section[:60]]
        words = re.findall(r"\w+", text.casefold())
        lengths.append(len(words))
        if detail:
            detail_rows.append([number, section[:60], len(words)])
        groups["repetición literal", text.casefold()].append(location)
        if len(words) >= 3:
            groups["apertura compartida", " ".join(words[:3])].append(location)
        if section != previous or not ORDINAL.match(text):
            close_run()
        if ORDINAL.match(text):
            ordinal_run.append(location)
        previous = section
        first = re.match(r"^(.+?[.!?])\s+\S", text)
        if first and 1 <= len(first[1].split()) <= 5:
            groups["apertura breve", first[1]].append(location)
    close_run()
    for (kind, sample), items in sorted(groups.items(),
                                         key=lambda item: -len(item[1])):
        if len(items) > 1 or kind == "apertura breve":
            flag(kind, items, sample)
    return dict(unidad="párrafo del cuerpo" if path.suffix.lower()==".docx" else "línea inicial",
                parrafos=len(lengths), palabras=sum(lengths),
                media=round(sum(lengths)/len(lengths), 1) if lengths else 0,
                grupos=dict(counts), omitidos=sum(counts.values())-len(candidates),
                candidatos=candidates, extensiones=detail_rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archivo", type=Path)
    parser.add_argument("--limite", type=int, default=20)
    parser.add_argument("--detalle", action="store_true", help="Incluir número, sección y palabras por párrafo")
    args = parser.parse_args()
    if args.limite < 1:
        parser.error("El límite debe ser positivo")
    try:
        print(json.dumps(diagnose(args.archivo, args.limite, args.detalle), ensure_ascii=False))
    except (OSError, ValueError, KeyError, BadZipFile, ET.ParseError) as exc:
        parser.error(str(exc))
