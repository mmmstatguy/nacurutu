"""Forma canónica y huellas. Única implementación para aprobar, verificar, empaquetar e instalar."""
import hashlib
import json
from pathlib import Path, PurePosixPath

APROBACIONES = Path(__file__).resolve().parents[1] / "aprobaciones.json"
BINARIOS = {".png"}


def canonico(nombre, datos):
    """Texto en UTF-8 con saltos LF. Los binarios pasan sin cambios."""
    if PurePosixPath(str(nombre).replace("\\", "/")).suffix.lower() in BINARIOS:
        return datos
    datos = datos.replace(b"\r\n", b"\n")
    if b"\r" in datos or b"\0" in datos:
        raise ValueError(f"Salto de línea o byte no admitido en {nombre}")
    try:
        datos.decode("utf8")
    except UnicodeDecodeError as error:
        raise ValueError(f"El archivo no está en UTF-8: {nombre}") from error
    return datos


def leer(ruta):
    return canonico(ruta.name, ruta.read_bytes())


def huella(datos):
    return hashlib.sha256(datos).hexdigest()


def aprobadas(ruta=APROBACIONES):
    return json.loads(ruta.read_text(encoding="utf8"))["huellas"]
