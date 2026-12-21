"""Valida el repositorio construido: IDs, títulos, enlaces, SVG, secciones y diagramas."""
import re
import sys
import xml.etree.ElementTree as ET
from urllib.parse import unquote

import comun as c
from validar_datos import validar

errores = [e for n in range(1, 61) for e in validar(n)]
bs = c.programa()
mods = c.modulos(bs)
clases = [cl for m in mods for cl in m["clases"]]
todas = [cl for cl in clases if cl["escrita"]]
usados = sorted(m["datos"]["parte"] for m in mods if m["datos"])
if usados != list(range(1, 61)):
    errores.append("programa.txt: cada archivo de data/partes debe usarse una sola vez")
titulos = {}
for cl in clases:
    k = c.slug(cl["titulo"])
    if k in titulos:
        errores.append(f"título repetido: {titulos[k]} y {cl['id']}: {cl['titulo']}")
    titulos[k] = cl["id"]

secciones = None
for cl in todas:
    s = re.findall(r"^## .+$", (c.RAIZ / cl["ruta"]).read_text(encoding="utf-8"), re.M)
    secciones = secciones or s
    if s != secciones:
        errores.append(f"{cl['id']}: secciones distintas")

mds = [p for p in c.RAIZ.rglob("*.md") if ".git" not in p.parts]
for p in mds:
    t = p.read_text(encoding="utf-8")
    rutap = p.relative_to(c.RAIZ).as_posix()
    if rutap != "data/ESPECIFICACION.md" and ".svg)" not in t:
        errores.append(f"{rutap}: sin diagrama")
    sin_codigo = re.sub(r"```.*?```", "", t, flags=re.S)
    for d in re.findall(r"\]\(([^)\s]+)\)", sin_codigo):
        if d.startswith(("http", "#", "mailto:")):
            continue
        if not (p.parent / unquote(d.split("#")[0])).exists():
            errores.append(f"{rutap}: enlace roto {d}")

svgs = list((c.RAIZ / "assets").rglob("*.svg"))
for p in svgs:
    try:
        raiz = ET.parse(p).getroot()
        for etiqueta in ("title", "desc"):
            if raiz.find("{http://www.w3.org/2000/svg}" + etiqueta) is None:
                errores.append(f"{p.name}: sin {etiqueta}")
    except ET.ParseError as e:
        errores.append(f"{p.relative_to(c.RAIZ)}: {e}")

print("\n".join(errores[:80]) or f"OK · {len(bs)} bloques · {len(mods)} módulos · {len(clases)} clases ({len(todas)} redactadas) · {len(mds)} md · {len(svgs)} svg")
sys.exit(bool(errores))
