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

BLOQUES = [
    ("A", "Fundamentos y método", range(1, 4), "#1d4ed8", "Qué es la psicología como ciencia, cómo investiga y cómo analiza sus datos."),
    ("B", "Biología y procesos psicológicos", range(4, 13), "#7c3aed", "Las bases biológicas y los procesos de percibir, atender, aprender, recordar, pensar y sentir."),
    ("C", "Desarrollo, personalidad y sociedad", range(13, 20), "#0f766e", "Cómo cambia una persona a lo largo de la vida, en qué se diferencia de otras y cómo actúa con ellas."),
    ("D", "Medición y evaluación", range(20, 24), "#0369a1", "Cómo se mide lo psicológico y cómo se evalúa a una persona con rigor."),
    ("E", "Psicopatología", range(24, 29), "#b91c1c", "Cómo se describe, clasifica y explica el malestar y los trastornos mentales."),
    ("F", "Intervención", range(29, 34), "#be185d", "Qué hacen las psicoterapias, qué evidencia las respalda y dónde están sus límites."),
    ("G", "Ámbitos aplicados", range(34, 48), "#b45309", "Psicología en escuelas, organizaciones, tribunales, salud, comunidad, consumo y tecnología."),
    ("H", "IA y psicología computacional", range(48, 51), "#475569", "La relación entre personas y sistemas de IA, y los modelos computacionales de la mente."),
    ("I", "Bienestar, cultura y problemas sociales", range(51, 56), "#047857", "Bienestar, sexualidad, cultura, conducta colectiva y problemas sociales."),
    ("J", "Ética, ciencia crítica e integración", range(56, 61), "#92400e", "Ética profesional, replicación, pseudociencia, métodos avanzados e integración experta."),
]


def bloque_de(n):
    return next(b for b in BLOQUES if n in b[2])


def slug(t):
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def partes():
    res = []
    for n in range(1, 61):
        d = json.loads((RAIZ / "data" / "partes" / f"{n:02d}.json").read_text(encoding="utf-8"))
        d["parte"] = n
        d["dir"] = f"curriculum/partes/{n:02d}-{slug(d['nombre'])}"
        for i, c in enumerate(d["clases"]):
            c["num"] = (n - 1) * 20 + i + 1
            c["id"] = f"{c['num']:04d}"
            c["ruta"] = f"{d['dir']}/{c['id']}.md"
            c["conceptos"] = [[t[:1].upper() + t[1:], e[:1].upper() + e[1:]] for t, e in c["conceptos"]]
        res.append(d)
    return res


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
