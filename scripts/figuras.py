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


def portada(partes):
    total = sum(len(p["clases"]) for p in partes)
    s = texto(480, 62, c.NOMBRE, 36, "#fff", 700) + texto(480, 100, "Psicología: ciencia, evaluación, intervención y aplicación", 21, "#c4b5fd")
    s += texto(480, 134, "Evidencia antes que popularidad · controversias a la vista · límites profesionales explícitos", 15, "#cbd5e1")
    for i, (v, l) in enumerate([("60", "partes"), (c.num(total), "clases"), ("10", "bloques"), ("16", "rutas")]):
        x = 40 + i * 222
        s += f"<rect x='{x}' y='160' width='208' height='96' rx='12' fill='#fff' fill-opacity='.08' stroke='#a78bfa' stroke-opacity='.5'/>"
        s += texto(x + 104, 208, v, 42, "#fff", 700) + texto(x + 104, 237, l, 17, "#cbd5e1")
    for i, (letra, _, rango, color, _) in enumerate(c.BLOQUES):
        x = 40 + i * 88
        s += caja(x + 2, 282, 84, 78, color) + texto(x + 44, 315, letra, 22, "#fff", 700) + texto(x + 44, 340, f"{rango[0]:02d}–{rango[-1]:02d}", 12, "#fff")
    return svg(960, 390, c.NOMBRE, "Portada con las cifras y los diez bloques del programa.", s, "#1e1b4b")


def mapa_partes(partes):
    s = texto(480, 40, "Las 60 partes del programa", 24, peso=700)
    for p in partes:
        n = p["parte"]
        x, y = 20 + (n - 1) % 6 * 154, 62 + (n - 1) // 6 * 66
        s += f"<g><title>{c.x(p['nombre'])}</title>" + caja(x, y, 148, 60, c.bloque_de(n)[3])
        s += texto(x + 74, y + 18, f"{n:02d}", 14, "#fff", 700) + parrafo(x + 74, y + 39, p["nombre"], 23, 2, 10.5, "#fff") + "</g>"
    for i, (letra, nombre, _, color, _) in enumerate(c.BLOQUES):
        x, y = 20 + i % 3 * 310, 740 + i // 3 * 24
        s += caja(x, y, 14, 14, color, rx=3) + texto(x + 20, y + 12, f"{letra} · {nombre}", 12, "#334155", ancla="start")
    return svg(960, 850, "Mapa de las 60 partes", "Partes en filas de seis, coloreadas por bloque.", s)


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


def bloque(letra, partes):
    _, nombre, _, color, _ = next(b for b in c.BLOQUES if b[0] == letra)
    filas = (len(partes) + 2) // 3
    s = caja(0, 0, 960, 64, color) + texto(480, 40, f"Bloque {letra} · {nombre}", 22, "#fff", 700)
    for i, p in enumerate(partes):
        x, y = 30 + i % 3 * 306, 86 + i // 3 * 92
        s += caja(x, y, 288, 74, "#fff", color) + texto(x + 30, y + 44, f"{p['parte']:02d}", 22, color, 700)
        s += parrafo(x + 168, y + 30, p["nombre"], 28, 2, 14, peso=700)
        s += texto(x + 168, y + 63, f"Clases {p['clases'][0]['id']}–{p['clases'][-1]['id']}", 11, "#64748b")
    return svg(960, 94 + filas * 92, f"Bloque {letra}: {nombre}", "; ".join(p["nombre"] for p in partes), s)


def cabecera_parte(p):
    n = p["parte"]
    letra, bn, _, color, _ = c.bloque_de(n)
    s = caja(0, 0, 250, 250, color, rx=14) + texto(125, 135, f"{n:02d}", 84, "#fff", 700) + texto(125, 185, f"Bloque {letra}", 18, "#fff")
    s += parrafo(605, 52, p["nombre"], 36, 2, 30, peso=700) + parrafo(605, 116, p["objetivo"], 80, 3, 15, "#475569")
    for i, g in enumerate(p["glosario"][:8]):
        x, y = 274 + i % 4 * 168, 158 + i // 4 * 40
        s += caja(x, y, 160, 32, "#fff", color, 16) + parrafo(x + 80, y + 16, g["termino"], 24, 2, 11, salto=12)
    return svg(960, 250, f"Parte {n:02d}: {p['nombre']}", p["objetivo"], s)


def recorrido(p):
    color = c.bloque_de(p["parte"])[3]
    s = texto(480, 36, f"Recorrido de las 20 clases · Parte {p['parte']:02d}", 20, peso=700)
    for i, cl in enumerate(p["clases"]):
        fila, col = i // 4, i % 4
        if fila % 2:
            col = 3 - col
        x, y = 30 + col * 232, 58 + fila * 100
        s += f"<g><title>{c.x(cl['id'] + ' · ' + cl['titulo'])}</title>" + caja(x, y, 204, 76, "#fff", color)
        s += texto(x + 102, y + 19, cl["id"], 13, color, 700) + parrafo(x + 102, y + 48, cl["titulo"], 30, 3, 11.5, salto=13.5) + "</g>"
        if i < 19:
            if i % 4 == 3:
                s += texto(x + 102, y + 94, "▼", 12, "#94a3b8")
            else:
                s += texto(x + (-14 if fila % 2 else 218), y + 43, "‹" if fila % 2 else "›", 22, "#64748b", 700)
    return svg(960, 570, f"Recorrido de la parte {p['parte']}", "; ".join(cl["titulo"] for cl in p["clases"]), s)


def mapa_clase(p, cl):
    color = c.bloque_de(p["parte"])[3]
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


def ruta(nombre, partes):
    filas = (len(partes) + 4) // 5
    s = texto(480, 36, f"Ruta: {nombre}", 20, peso=700)
    for i, p in enumerate(partes):
        x, y = 22 + i % 5 * 188, 58 + i // 5 * 92
        color = c.bloque_de(p["parte"])[3]
        s += caja(x, y, 164, 72, color) + texto(x + 82, y + 22, f"{i + 1} · parte {p['parte']:02d}", 12, "#fff", 700)
        s += parrafo(x + 82, y + 48, p["nombre"], 25, 2, 11, "#fff")
        if i < len(partes) - 1 and i % 5 < 4:
            s += texto(x + 176, y + 43, "›", 20, "#64748b", 700)
    return svg(960, 70 + filas * 92, f"Ruta {nombre}", " → ".join(p["nombre"] for p in partes), s)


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
