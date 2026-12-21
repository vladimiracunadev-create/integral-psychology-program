"""Figuras SVG originales generadas a partir de los datos."""
import textwrap

import comun as c

F = "font-family='Segoe UI, Helvetica, Arial, sans-serif'"


def svg(w, h, titulo, desc, cuerpo, fondo="#f8fafc"):
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}' {F} role='img'>"
            f"<title>{c.x(titulo)}</title><desc>{c.x(desc)}</desc>"
            f"<rect width='{w}' height='{h}' rx='14' fill='{fondo}'/>{cuerpo}</svg>")


def texto(x, y, t, tam=14, color="#0f172a", peso=400, ancla="middle"):
    return (f"<text x='{x}' y='{y}' text-anchor='{ancla}' font-size='{tam}' font-weight='{peso}' "
            f"fill='{color}'>{c.x(t)}</text>")


def parrafo(x, y, t, ancho, lineas, tam=13, color="#0f172a", peso=400, ancla="middle", salto=None):
    """Texto multilínea centrado verticalmente en `y`, con elipsis si no cabe."""
    ls = textwrap.wrap(str(t), ancho)
    if len(ls) > lineas:
        ls = ls[:lineas]
        ls[-1] = ls[-1][: ancho - 1].rstrip(" ,;:") + "…"
    salto = salto or tam * 1.25
    y0 = y - salto * (len(ls) - 1) / 2 + tam * 0.35
    return "".join(texto(x, round(y0 + i * salto, 1), l, tam, color, peso, ancla) for i, l in enumerate(ls))


def caja(x, y, w, h, relleno, borde="none", rx=10):
    return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{rx}' fill='{relleno}' stroke='{borde}'/>"


def linea(x1, y1, x2, y2, color="#94a3b8"):
    return f"<path d='M{x1} {y1}L{x2} {y2}' stroke='{color}' stroke-width='2' fill='none'/>"


def portada(bloques):
    mods = c.modulos(bloques)
    total = sum(len(m["clases"]) for m in mods)
    s = texto(480, 62, c.NOMBRE, 36, "#fff", 700) + texto(480, 100, "Psicología: ciencia, evaluación, intervención y aplicación", 21, "#c4b5fd")
    s += texto(480, 134, "Evidencia antes que popularidad · controversias a la vista · límites profesionales explícitos", 15, "#cbd5e1")
    for i, (v, l) in enumerate([(str(len(bloques)), "bloques"), (str(len(mods)), "módulos"), (c.num(total), "clases"), ("16", "rutas")]):
        x = 40 + i * 222
        s += f"<rect x='{x}' y='160' width='208' height='96' rx='12' fill='#fff' fill-opacity='.08' stroke='#a78bfa' stroke-opacity='.5'/>"
        s += texto(x + 104, 208, v, 42, "#fff", 700) + texto(x + 104, 237, l, 17, "#cbd5e1")
    for i, b in enumerate(bloques):
        x, y = 40 + i % 9 * 99, 280 + i // 9 * 70
        s += f"<g><title>{c.x(b['nombre'])}</title>" + caja(x, y, 90, 60, b["color"]) + texto(x + 45, y + 38, str(b["num"]), 22, "#fff", 700) + "</g>"
    return svg(960, 430, c.NOMBRE, "Portada del programa: " + "; ".join(b["nombre"] for b in bloques) + ".", s, "#1e1b4b")


def mapa_programa(bloques):
    s = texto(480, 36, "Bloques y módulos del programa", 24, peso=700)
    for i, b in enumerate(bloques):
        y = 58 + i * 46
        s += caja(10, y, 300, 40, b["color"]) + parrafo(160, y + 20, f"{b['num']}. {b['nombre']}", 42, 2, 12, "#fff", 700)
        for j, m in enumerate(b["modulos"]):
            x = 318 + j * 63
            s += f"<g><title>{c.x(m['code'] + ' ' + m['nombre'])}</title>"
            s += caja(x, y, 58, 40, "#fff", b["color"], 6) + texto(x + 29, y + 25, m["code"], 13, b["color"], 700) + "</g>"
    return svg(960, 66 + len(bloques) * 46, "Mapa del programa", "Cada fila es un bloque y cada casilla un módulo.", s)


def flujo():
    pasos = ["Pregunta central", "Conceptos", "Evidencia a favor", "Límites y debate", "Caso y práctica", "Autoevaluación", "Repaso a 7 y 30 días"]
    s = texto(490, 40, "Ciclo de estudio de cada clase", 22, peso=700)
    for i, t in enumerate(pasos):
        x = 20 + i * 136
        s += caja(x, 66, 120, 100, "#4c1d95") + texto(x + 60, 98, str(i + 1), 24, "#fff", 700) + parrafo(x + 60, 132, t, 16, 2, 12.5, "#fff")
        if i < 6:
            s += texto(x + 128, 121, "›", 22, "#64748b", 700)
    s += texto(490, 194, "Si no puedes reconstruirlo sin mirar, todavía no está aprendido.", 13, "#475569")
    return svg(980, 214, "Ciclo de estudio", ", ".join(pasos) + ".", s)


def escala_evidencia(cuentas, titulo="Nivel de evidencia declarado por clase"):
    s = texto(480, 36, titulo, 20, peso=700)
    mayor = max(cuentas.values()) or 1
    for i, (nivel, v) in enumerate(sorted(cuentas.items(), key=lambda kv: -kv[1])):
        y = 58 + i * 34
        w = max(4, round(560 * v / mayor))
        s += texto(250, y + 18, nivel, 13, ancla="end") + caja(264, y + 2, w, 24, "#6d28d9", rx=4)
        s += texto(272 + w, y + 19, c.num(v), 13, "#334155", 700, "start")
    return svg(960, 72 + 34 * len(cuentas), titulo, "; ".join(f"{k}: {v}" for k, v in cuentas.items()), s)


def bloque(b):
    ms = b["modulos"]
    filas = (len(ms) + 2) // 3
    s = caja(0, 0, 960, 64, b["color"]) + texto(480, 40, f"Bloque {b['num']} · {b['nombre']}", 22, "#fff", 700)
    for i, m in enumerate(ms):
        x, y = 30 + i % 3 * 306, 86 + i // 3 * 92
        s += caja(x, y, 288, 74, "#fff", b["color"]) + texto(x + 32, y + 43, m["code"], 17, b["color"], 700)
        s += parrafo(x + 170, y + 37, m["nombre"], 28, 3, 13, peso=700)
    return svg(960, 94 + filas * 92, f"Bloque {b['num']}: {b['nombre']}", "; ".join(m["nombre"] for m in ms), s)


def cabecera_modulo(m):
    color = m["bloque"]["color"]
    s = caja(0, 0, 250, 250, color, rx=14) + texto(125, 135, m["code"], 68, "#fff", 700) + texto(125, 185, f"Bloque {m['bloque']['num']}", 18, "#fff")
    s += parrafo(605, 52, m["nombre"], 40, 2, 28, peso=700)
    objetivo = m["datos"]["objetivo"] if m["datos"] else m["contenido"]
    s += parrafo(605, 116, objetivo, 80, 3, 15, "#475569")
    temas = [g["termino"] for g in m["datos"]["glosario"]] if m["datos"] else [x.strip() for x in m["contenido"].split(",")]
    for i, t_ in enumerate(temas[:8]):
        x, y = 274 + i % 4 * 168, 158 + i // 4 * 40
        s += caja(x, y, 160, 32, "#fff", color, 16) + parrafo(x + 80, y + 16, t_, 24, 2, 11, salto=12)
    return svg(960, 250, f"Módulo {m['code']}: {m['nombre']}", objetivo, s)


def recorrido(m):
    color = m["bloque"]["color"]
    s = texto(480, 36, f"Recorrido de las clases · Módulo {m['code']}", 20, peso=700)
    total = len(m["clases"])
    for i, cl in enumerate(m["clases"]):
        fila, col = i // 4, i % 4
        x, y = 30 + col * 232, 58 + fila * 100
        borde = color if cl["escrita"] else "#94a3b8"
        s += f"<g><title>{c.x(cl['id'] + ' · ' + cl['titulo'])}</title>" + caja(x, y, 204, 76, "#fff" if cl["escrita"] else "#f1f5f9", borde)
        s += texto(x + 102, y + 19, cl["id"], 13, borde, 700) + parrafo(x + 102, y + 48, cl["titulo"], 30, 3, 11.5, salto=13.5) + "</g>"
        if col < 3 and i < total - 1:
            s += texto(x + 218, y + 43, "›", 22, "#64748b", 700)
    return svg(960, 70 + (total + 3) // 4 * 100, f"Recorrido del módulo {m['code']}", "; ".join(cl["titulo"] for cl in m["clases"]), s)


def mapa_clase(m, cl):
    color = m["bloque"]["color"]
    s = caja(300, 14, 360, 80, color) + parrafo(480, 54, cl["titulo"], 38, 3, 16, "#fff", 700)
    for i, (t, d) in enumerate(cl["conceptos"]):
        px = 16 + i * 236
        s += linea(480, 94, px + 110, 130, color) + caja(px, 130, 220, 118, "#fff", color)
        s += parrafo(px + 110, 152, t, 28, 2, 13, color, 700) + parrafo(px + 110, 208, d, 33, 5, 11, "#334155", salto=13.5)
    for i, (rot, t, fondo, borde) in enumerate([("A favor", cl["evidencia_favor"], "#ecfdf5", "#059669"),
                                               ("Límites", cl["limites"], "#fff7ed", "#c2410c")]):
        px = 16 + i * 472
        s += caja(px, 264, 456, 112, fondo, borde) + texto(px + 228, 284, rot, 13, borde, 700)
        s += parrafo(px + 228, 330, t, 70, 5, 11.5, salto=14.5)
    s += texto(480, 400, f"Clase {cl['id']} · Nivel de evidencia: {cl['nivel']}", 12, "#475569", 700)
    return svg(960, 416, f"Mapa conceptual de la clase {cl['id']}", cl["pregunta"], s)


def ruta(nombre, mods):
    filas = (len(mods) + 4) // 5
    s = texto(480, 36, f"Ruta: {nombre}", 20, peso=700)
    for i, m in enumerate(mods):
        x, y = 22 + i % 5 * 188, 58 + i // 5 * 92
        s += caja(x, y, 164, 72, m["bloque"]["color"]) + texto(x + 82, y + 18, f"{i + 1} · módulo {m['code']}", 12, "#fff", 700)
        s += parrafo(x + 82, y + 47, m["nombre"], 25, 3, 11, "#fff", salto=12)
        if i < len(mods) - 1 and i % 5 < 4:
            s += texto(x + 176, y + 43, "›", 20, "#64748b", 700)
    return svg(960, 70 + filas * 92, f"Ruta {nombre}", " → ".join(m["nombre"] for m in mods), s)


def banda(titulo, pasos, desc, color="#4c1d95"):
    """Diagrama de pasos para documentos estáticos."""
    n = len(pasos)
    w = (940 - 14 * (n - 1)) / n
    s = texto(480, 34, titulo, 19, peso=700)
    for i, t in enumerate(pasos):
        x = round(10 + i * (w + 14), 1)
        s += caja(x, 52, round(w, 1), 76, color) + parrafo(round(x + w / 2, 1), 90, t, max(10, int(w / 7.2)), 3, 12.5, "#fff")
        if i < n - 1:
            s += texto(round(x + w + 7, 1), 96, "›", 18, "#64748b", 700)
    return svg(960, 144, titulo, desc, s)
