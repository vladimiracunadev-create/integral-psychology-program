"""Utilidades compartidas: bloques, datos, rutas relativas y escritura."""
import json
import os
import re
import unicodedata
from pathlib import Path
from xml.sax.saxutils import escape

RAIZ = Path(__file__).resolve().parent.parent
NOMBRE = "Integral Psychology Program"
REPO = "vladimiracunadev-create/integral-psychology-program"
VERSION = "0.2.0"

COLORES = ["#1d4ed8", "#4338ca", "#7c3aed", "#9333ea", "#0f766e", "#047857", "#0369a1", "#b91c1c", "#be185d",
           "#c2410c", "#b45309", "#a16207", "#475569", "#4d7c0f", "#0e7490", "#6d28d9", "#92400e"]


def slug(t):
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def partes():
    """Clases redactadas, por archivo data/partes/NN.json."""
    res = []
    for n in range(1, 61):
        d = json.loads((RAIZ / "data" / "partes" / f"{n:02d}.json").read_text(encoding="utf-8"))
        d["parte"] = n
        for cl in d["clases"]:
            cl["conceptos"] = [[t[:1].upper() + t[1:], e[:1].upper() + e[1:]] for t, e in cl["conceptos"]]
        res.append(d)
    return res


def programa():
    """data/programa.txt + data/partes → bloques → módulos → clases (redactadas o por redactar)."""
    datos, bloques = partes(), []
    for linea in (RAIZ / "data" / "programa.txt").read_text(encoding="utf-8").splitlines():
        if linea.startswith("## "):
            nombre, desc = [x.strip() for x in linea[3:].split("|")]
            n = len(bloques) + 1
            bloques.append({"num": n, "nombre": nombre, "desc": desc, "color": COLORES[(n - 1) % len(COLORES)],
                            "pagina": f"curriculum/bloques/{n:02d}-{slug(nombre)}.md", "modulos": []})
        elif linea and not linea.startswith("#"):
            clave, nombre, contenido, nuevas = [x.strip() for x in linea.split("|")]
            b = bloques[-1]
            i = len(b["modulos"]) + 1
            d = None if clave == "+" else datos[int(clave) - 1]
            m = {"code": f"{b['num']}.{i}", "bloque": b, "nombre": nombre, "contenido": contenido, "datos": d,
                 "dir": f"curriculum/modulos/{b['num']:02d}-{i:02d}-{slug(nombre)}"}
            pendientes = [{"titulo": x.strip(), "escrita": False} for x in nuevas.split(";") if x.strip()]
            escritas = [dict(cl, escrita=True) for cl in d["clases"]] if d else []
            # las tres clases de cierre ya redactadas quedan al final
            m["clases"] = escritas[:-3] + pendientes + escritas[-3:]
            for k, cl in enumerate(m["clases"], 1):
                cl["pos"] = k
                cl["id"] = f"{b['num']:02d}.{i:02d}.{k:02d}"
                cl["ruta"] = f"{m['dir']}/{k:02d}.md" if cl["escrita"] else None
            b["modulos"].append(m)
    return bloques


def modulos(bloques):
    return [m for b in bloques for m in b["modulos"]]


def rel(destino, desde):
    """Ruta relativa desde el archivo `desde` hasta `destino` (ambas desde la raíz)."""
    return os.path.relpath(RAIZ / destino, (RAIZ / desde).parent).replace(os.sep, "/")


def celda(t):
    return str(t).replace("|", "\\|").replace("\n", " ")


def x(t):
    return escape(str(t), {"'": "&#39;", '"': "&quot;"})


def num(n):
    return f"{n:,}".replace(",", ".")


def escribir(ruta, texto):
    p = RAIZ / ruta
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(texto.rstrip() + "\n", encoding="utf-8")
