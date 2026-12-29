"""Instalación personal o por proyecto. No sustituye instalaciones."""
import argparse
import json
import subprocess
import os
import re
import tempfile
from pathlib import Path

from integridad import aprobadas, huella, leer

ROOT=Path(__file__).resolve().parents[1]
DIRS=("skills","tools","telarana","schemas","workflows","docs","examples")
COORDINATOR = "nacurutu"
DISPLAY_ICONS = {Path("assets/icon-128.png"), Path("assets/icon-512.png")}
SOURCE_ICONS = {"assets/icon.png", "assets/icon-32.png", "assets/icon-64.png"}
METADATA = Path("skills") / COORDINATOR / "agents/openai.yaml"


def installed_path(path):
    if path in DISPLAY_ICONS:
        return Path("skills") / COORDINATOR / path
    return path


def installed_bytes(path):
    data = leer(ROOT / path)
    if path == METADATA:
        return data.replace(b"../../assets/", b"./assets/")
    return data


def unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError(f"Claves repetidas en distribucion.json: {[k for k, _ in pairs]}")
    return result


def check_config(config):
    """Las cantidades salen del manifiesto. Una habilidad técnica puede no ser una dimensión académica."""
    skills, files, dimensions = config["habilidades"], config["archivos"], config["dimensiones_academicas"]
    if len(files) != len(set(files)) or len(dimensions) != len(set(dimensions)):
        raise ValueError("Archivos o dimensiones repetidos en distribucion.json")
    if COORDINATOR not in dimensions or not set(dimensions) <= set(skills):
        raise ValueError("Hay dimensiones académicas sin habilidad")
    folders = {Path(p).parts[1] for p in files if p.startswith("skills/")}
    if folders != set(skills):
        raise ValueError(f"Las carpetas de skills no coinciden con las habilidades: {folders ^ set(skills)}")
    for skill, paths in skills.items():
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", skill) or len(skill) > 64:
            raise ValueError(f"Nombre de habilidad inválido: {skill}")
        if len(paths) != len(set(paths)) or not {"LICENSE", f"skills/{skill}/SKILL.md"} <= set(paths):
            raise ValueError(f"Dependencias repetidas o incompletas en {skill}")
        if not set(paths) <= set(files):
            raise ValueError(f"Dependencias no autorizadas en {skill}: {set(paths) - set(files)}")
    unused = set(files) - {p for paths in skills.values() for p in paths} - SOURCE_ICONS
    if unused:
        raise ValueError(f"Archivos que ninguna habilidad usa: {unused}")
    return config


CONFIG = check_config(json.loads((ROOT / "distribucion.json").read_text(encoding="utf8"), object_pairs_hook=unique))
DIMENSIONS = CONFIG["dimensiones_academicas"]
ALLOWED = {Path(name) for name in CONFIG["archivos"]}
EXCLUDED = {Path(name) for name in CONFIG["excluidos"]}
APPROVED = aprobadas()


def installed_hashes():
    return {
        installed_path(path): huella(installed_bytes(path)) if path == METADATA else APPROVED[path.as_posix()]
        for path in ALLOWED if path.as_posix() not in SOURCE_ICONS
    }


def inventory(base):
    source = base == ROOT
    approved = APPROVED if source else installed_hashes()
    expected = ALLOWED if source else set(approved)
    if source and (ROOT / ".git").exists():
        tracked = subprocess.check_output(["git", "ls-files", "-z", "--", *DIRS, "assets", "LICENSE"], cwd=ROOT)
        unknown = expected - {Path(name) for name in tracked.decode().split("\0") if name}
        if unknown:
            raise ValueError(f"Archivos sin seguimiento: {sorted(unknown)}")
    candidates = [base / "LICENSE"]
    for name in (*DIRS, "assets") if source else DIRS:
        directory = base / name
        if not directory.is_dir() or directory.resolve() != directory:
            raise ValueError(f"Directorio incorrecto: {directory}")
        for path in directory.rglob("*"):
            if path.is_symlink() or path.resolve() != path:
                raise ValueError(f"Enlace inesperado: {path}")
            if path.is_file() and "__pycache__" not in path.parts:
                candidates.append(path)
    result = {}
    for path in candidates:
        rel = path.relative_to(base)
        if source and rel in EXCLUDED:
            continue
        if rel not in expected or path.resolve() != path:
            raise ValueError(f"Archivo no autorizado: {rel}")
        digest = huella(leer(path))
        if digest != approved.get(rel.as_posix() if source else rel):
            raise ValueError(f"El archivo {rel} difiere de la distribución. Extraé una copia íntegra y volvé a verificar.")
        result[rel] = digest
    if expected != set(result):
        raise ValueError(f"Faltan archivos: {expected - set(result)}")
    if source:
        for name in SOURCE_ICONS:
            del result[Path(name)]
    return result


def install(project,verify):
    dest=project.resolve()/".agents"
    if dest == ROOT or ROOT in dest.parents:
        raise ValueError("Elegí un proyecto externo al repositorio")
    origin=inventory(ROOT)
    expected = installed_hashes()
    if verify:
        if dest.is_symlink() or inventory(dest) != expected:
            raise ValueError("La instalación difiere de la distribución")
        print("Verificados",len(origin),"archivos")
        return
    if os.path.lexists(dest):
        raise FileExistsError(f"Ya existe {dest}. Usá otra carpeta o --verificar.")
    dest.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as temp:
        stage=Path(temp)/"paquete"
        for path in origin:
            target = stage / installed_path(path)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(installed_bytes(path))
        if inventory(stage) != expected or os.path.lexists(dest):
            raise ValueError("Cambio inesperado durante la instalación")
        stage.rename(dest)
    print("Instalación local",dest)



SHARED=Path("nacurutu")


def location(path):
    return installed_path(path) if path.parts[0]=="skills" or path in DISPLAY_ICONS else SHARED/path


def relocated_bytes(path, destination):
    data=installed_bytes(path)
    if path.suffix!=".md":
        return data

    def relocate(match):
        link=match[1]
        if link.startswith(("#","https://","http://")):
            return match[0]
        file, separator, fragment = link.partition("#")
        target=(ROOT/path.parent/file).resolve().relative_to(ROOT)
        relative=os.path.relpath(destination(target),destination(path).parent)
        return "]("+Path(relative).as_posix()+separator+fragment+")"

    return re.sub(r"\]\(([^)]+)\)",relocate,data.decode("utf8")).encode("utf8")


def personal(verify):
    home=Path(os.environ.get("CODEX_HOME") or Path.home()/".codex").expanduser().resolve()
    if home==ROOT or ROOT in home.parents:
        raise ValueError("Elegí una instalación externa a la distribución")
    files={location(p):relocated_bytes(p, location) for p in inventory(ROOT)}
    groups=sorted({Path(*p.parts[:2]) if p.parts[0]=="skills" else SHARED for p in files})
    if len(groups)!=len(CONFIG["habilidades"])+1:
        raise ValueError("Las carpetas no coinciden con las habilidades declaradas y sus recursos")
    skills=home/"skills"
    if skills.resolve()!=skills:
        raise ValueError("El directorio de habilidades es un enlace")
    for group in groups:
        dest=home/group
        if verify:
            if not dest.is_dir() or dest.resolve()!=dest:
                raise ValueError(f"Carpeta ausente o enlazada: {dest}")
        elif os.path.lexists(dest):
            raise FileExistsError(f"Ya existe {dest}. Verificá o respaldá antes de instalar.")
    if verify:
        for path,data in files.items():
            file=home/path
            if file.resolve()!=file or not file.is_file() or leer(file)!=data:
                raise ValueError(f"Falta o difiere {file}")
        print("Verificados",len(files),"archivos en",home)
        return
    skills.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=home) as tmp:
        stage=Path(tmp)
        for path,data in files.items():
            (stage/path).parent.mkdir(parents=True,exist_ok=True)
            (stage/path).write_bytes(data)
        moved=[]
        try:
            for group in groups:
                if os.path.lexists(home/group):
                    raise FileExistsError(home/group)
                (stage/group).rename(home/group)
                moved.append(group)
            personal(True)
        except BaseException:
            for group in reversed(moved):
                (home/group).rename(stage/group)
            raise
    print("Instalación personal completada")

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("proyecto",type=Path,nargs="?")
    p.add_argument("--personal",action="store_true")
    p.add_argument("--verificar",action="store_true")
    a=p.parse_args()
    if a.personal == bool(a.proyecto):
        p.error("Elegí un proyecto o --personal")
    try:
        if a.personal:
            personal(a.verificar)
        else:
            install(a.proyecto,a.verificar)
    except (OSError,ValueError) as error:
        p.error(str(error))
