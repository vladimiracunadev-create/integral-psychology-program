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


def envolver(t, ancho, tam, peso=400):
    """Parte el texto en líneas que caben en `ancho` píxeles (estimación holgada)."""
    letras = max(6, int(ancho / (tam * (0.62 if peso >= 600 else 0.57))))
    return textwrap.wrap(str(t), letras) or [""]


def salto_de(tam):
    return round(tam * 1.3, 1)


def bloque_texto(x, y, ls, tam, color="#0f172a", peso=400, ancla="middle"):
    """Líneas ya partidas, desde el borde superior `y`."""
    return "".join(texto(x, round(y + tam + i * salto_de(tam), 1), l, tam, color, peso, ancla) for i, l in enumerate(ls))


def centrado(x, y, ls, tam, color="#0f172a", peso=400, ancla="middle"):
    """Líneas ya partidas, centradas verticalmente en `y`."""
    return bloque_texto(x, round(y - (salto_de(tam) * (len(ls) - 1) + tam) / 2 - tam * 0.1, 1), ls, tam, color, peso, ancla)


def alto(ls, tam, margen=12):
    return round(salto_de(tam) * len(ls) + margen * 2)


def caja(x, y, w, h, relleno, borde="none", rx=10):
    return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{rx}' fill='{relleno}' stroke='{borde}'/>"


def linea(x1, y1, x2, y2, color="#94a3b8"):
    return f"<path d='M{x1} {y1}L{x2} {y2}' stroke='{color}' stroke-width='2' fill='none'/>"


def rejilla(items, cols, y, tam, peso, margen=14, hueco=14, minimo=0, x0=20, total=920):
    """Reparte textos en columnas; cada fila toma el alto de su texto más largo."""
    w = (total - hueco * (cols - 1)) / cols
    pos = []
    for f in range(0, len(items), cols):
        fila = [envolver(x, w - 2 * margen, tam, peso) for x in items[f:f + cols]]
        h = max(minimo, max(alto(ls, tam, margen) for ls in fila))
        pos += [(round(x0 + j * (w + hueco), 1), y, round(w, 1), h, ls) for j, ls in enumerate(fila)]
        y += h + hueco
    return pos, y


def titulo_figura(t, y=22, tam=24):
    ls = envolver(t, 900, tam, 700)
    return bloque_texto(480, y, ls, tam, peso=700), y + alto(ls, tam, 8)


def portada(bloques):
    mods = c.modulos(bloques)
    total = sum(len(m["clases"]) for m in mods)
    s = texto(480, 62, c.NOMBRE, 36, "#fff", 700) + texto(480, 100, "Psicología: ciencia, evaluación, intervención y aplicación", 22, "#c4b5fd")
    s += texto(480, 134, "Evidencia antes que popularidad · límites profesionales explícitos", 18, "#cbd5e1")
    for i, (v, l) in enumerate([(str(len(bloques)), "bloques"), (str(len(mods)), "módulos"), (c.num(total), "clases"), ("16", "rutas")]):
        x = 40 + i * 222
        s += f"<rect x='{x}' y='160' width='208' height='96' rx='12' fill='#fff' fill-opacity='.08' stroke='#a78bfa' stroke-opacity='.5'/>"
        s += texto(x + 104, 208, v, 42, "#fff", 700) + texto(x + 104, 240, l, 19, "#cbd5e1")
    for i, b in enumerate(bloques):
        x, y = 40 + i % 9 * 99, 280 + i // 9 * 70
        s += f"<g><title>{c.x(b['nombre'])}</title>" + caja(x, y, 90, 60, b["color"]) + texto(x + 45, y + 38, str(b["num"]), 22, "#fff", 700) + "</g>"
    return svg(960, 430, c.NOMBRE, "Portada del programa: " + "; ".join(b["nombre"] for b in bloques) + ".", s, "#1e1b4b")


def mapa_programa(bloques):
    s, y = titulo_figura("Bloques y módulos del programa", 18, 28)
    y += 6
    for i in range(0, len(bloques), 2):
        finales = []
        for j, b in enumerate(bloques[i:i + 2]):
            x = 16 + j * 472
            cab = envolver(f"{b['num']}. {b['nombre']}", 428, 18, 700)
            h_cab = alto(cab, 18, 10)
            yy = y + h_cab + 8
            filas = ""
            for m in b["modulos"]:
                ls = envolver(m["nombre"], 376, 16)
                filas += texto(x + 14, yy + 16, m["code"], 16, b["color"], 700, "start") + bloque_texto(x + 62, yy, ls, 16, ancla="start")
                yy += salto_de(16) * len(ls) + 5
            yy = round(yy + 8)
            s += caja(x, y, 456, yy - y, "#fff", b["color"]) + caja(x, y, 456, h_cab, b["color"]) + centrado(x + 228, y + h_cab / 2, cab, 18, "#fff", 700) + filas
            finales.append(yy)
        y = max(finales) + 14
    return svg(960, y, "Mapa del programa", "; ".join(f"{b['nombre']}: " + ", ".join(m["nombre"] for m in b["modulos"]) for b in bloques), s)


def flujo():
    pasos = ["Pregunta central", "Conceptos", "Evidencia a favor", "Límites y debate", "Caso y práctica", "Autoevaluación", "Repaso a 7 y 30 días"]
    return banda("Ciclo de estudio de cada clase", pasos, ", ".join(pasos) + ".")


def escala_evidencia(cuentas, titulo="Nivel de evidencia declarado por clase"):
    s, y = titulo_figura(titulo)
    mayor = max(cuentas.values()) or 1
    for nivel, v in sorted(cuentas.items(), key=lambda kv: -kv[1]):
        ls = envolver(nivel, 300, 17)
        h = max(34, alto(ls, 17, 6))
        w = max(4, round(500 * v / mayor))
        s += centrado(316, y + h / 2, ls, 17, ancla="end") + caja(330, y + 4, w, h - 8, "#6d28d9", rx=4)
        s += texto(340 + w, y + h / 2 + 6, c.num(v), 17, "#334155", 700, "start")
        y += h + 6
    return svg(960, y + 14, titulo, "; ".join(f"{k}: {v}" for k, v in cuentas.items()), s)


def bloque(b):
    ms = b["modulos"]
    cab = envolver(f"Bloque {b['num']} · {b['nombre']}", 900, 26, 700)
    h = alto(cab, 26, 16)
    s = caja(0, 0, 960, h, b["color"]) + centrado(480, h / 2, cab, 26, "#fff", 700)
    yy = h + 20
    for f in range(0, len(ms), 3):
        fila = [envolver(m["nombre"], 270, 18, 700) for m in ms[f:f + 3]]
        alto_fila = max(alto(ls, 18, 10) for ls in fila) + 30
        for j, (m, ls) in enumerate(zip(ms[f:f + 3], fila)):
            x = 20 + j * 311
            s += caja(x, yy, 298, alto_fila, "#fff", b["color"]) + texto(x + 149, yy + 26, m["code"], 18, b["color"], 700)
            s += centrado(x + 149, yy + 32 + (alto_fila - 36) / 2, ls, 18, peso=700)
        yy += alto_fila + 14
    return svg(960, yy + 6, f"Bloque {b['num']}: {b['nombre']}", "; ".join(m["nombre"] for m in ms), s)


def cabecera_modulo(m):
    color = m["bloque"]["color"]
    nombre = envolver(m["nombre"], 640, 30, 700)
    objetivo = envolver(m["datos"]["objetivo"] if m["datos"] else m["contenido"], 650, 18)
    derecha, y = bloque_texto(605, 18, nombre, 30, peso=700), 18 + alto(nombre, 30, 6)
    derecha += bloque_texto(605, y, objetivo, 18, "#475569")
    y += alto(objetivo, 18, 8)
    if m["datos"]:
        pos, y = rejilla([g["termino"] for g in m["datos"]["glosario"]][:8], 3, y + 4, 15, 400, margen=8, hueco=10, x0=270, total=670)
        for x, yy, w, h, ls in pos:
            derecha += caja(x, yy, w, h, "#fff", color, 14) + centrado(x + w / 2, yy + h / 2, ls, 15)
    else:
        derecha += texto(605, y + 26, f"{len(m['clases'])} clases · en preparación", 18, color, 700)
        y += 44
    h = max(230, y + 8)
    s = caja(0, 0, 250, h, color, rx=14) + texto(125, h / 2 + 8, m["code"], 68, "#fff", 700) + texto(125, h / 2 + 56, f"Bloque {m['bloque']['num']}", 22, "#fff")
    return svg(960, h, f"Módulo {m['code']}: {m['nombre']}", m["datos"]["objetivo"] if m["datos"] else m["contenido"], s + derecha)


def recorrido(m):
    color = m["bloque"]["color"]
    s, y = titulo_figura(f"Recorrido de las clases · Módulo {m['code']}")
    clases = m["clases"]
    for f in range(0, len(clases), 3):
        fila = [envolver(cl["titulo"], 270, 17) for cl in clases[f:f + 3]]
        h = max(alto(ls, 17, 8) for ls in fila) + 30
        for j, (cl, ls) in enumerate(zip(clases[f:f + 3], fila)):
            x = 20 + j * 311
            borde = color if cl["escrita"] else "#64748b"
            s += f"<g><title>{c.x(cl['id'] + ' · ' + cl['titulo'])}</title>" + caja(x, y, 298, h, "#fff" if cl["escrita"] else "#f1f5f9", borde)
            s += texto(x + 149, y + 24, cl["id"], 16, borde, 700) + centrado(x + 149, y + 30 + (h - 34) / 2, ls, 17) + "</g>"
        y += h + 14
    return svg(960, y + 6, f"Recorrido del módulo {m['code']}", "; ".join(cl["titulo"] for cl in clases), s)


def mapa_clase(m, cl):
    color = m["bloque"]["color"]
    cab = envolver(cl["titulo"], 600, 24, 700)
    h = alto(cab, 24, 14)
    s = caja(160, 16, 640, h, color) + centrado(480, 16 + h / 2, cab, 24, "#fff", 700)
    y = 16 + h + 18
    for f in range(0, len(cl["conceptos"]), 2):
        fila = [(envolver(a, 420, 19, 700), envolver(b, 420, 17)) for a, b in cl["conceptos"][f:f + 2]]
        hf = max(alto(a, 19, 0) + alto(b, 17, 0) for a, b in fila) + 30
        for j, (a, b) in enumerate(fila):
            x = 20 + j * 468
            s += caja(x, y, 452, hf, "#fff", color) + bloque_texto(x + 226, y + 10, a, 19, color, 700)
            s += bloque_texto(x + 226, y + 18 + alto(a, 19, 0), b, 17, "#334155")
        y += hf + 14
    for rot, t_, fondo, borde in [("A favor", cl["evidencia_favor"], "#ecfdf5", "#059669"), ("Límites", cl["limites"], "#fff7ed", "#c2410c")]:
        ls = envolver(t_, 880, 17)
        hf = alto(ls, 17, 10) + 30
        s += caja(20, y, 920, hf, fondo, borde) + texto(480, y + 27, rot, 19, borde, 700) + bloque_texto(480, y + 36, ls, 17)
        y += hf + 14
    s += texto(480, y + 16, f"Clase {cl['id']} · Nivel de evidencia: {cl['nivel']}", 16, "#475569", 700)
    return svg(960, y + 34, f"Mapa conceptual de la clase {cl['id']}", cl["pregunta"], s)


def ruta(nombre, mods):
    s, y = titulo_figura(f"Ruta: {nombre}")
    for f in range(0, len(mods), 4):
        fila = [envolver(m["nombre"], 192, 16) for m in mods[f:f + 4]]
        h = max(alto(ls, 16, 8) for ls in fila) + 32
        for j, (m, ls) in enumerate(zip(mods[f:f + 4], fila)):
            i, x = f + j, 16 + j * 236
            s += caja(x, y, 216, h, m["bloque"]["color"]) + texto(x + 108, y + 24, f"{i + 1} · módulo {m['code']}", 16, "#fff", 700)
            s += centrado(x + 108, y + 32 + (h - 36) / 2, ls, 16, "#fff")
            if i < len(mods) - 1 and j < 3:
                s += texto(x + 226, y + h / 2 + 7, "›", 22, "#64748b", 700)
        y += h + 16
    return svg(960, y + 4, f"Ruta {nombre}", " → ".join(m["nombre"] for m in mods), s)


def banda(titulo, pasos, desc, color="#4c1d95"):
    """Diagrama de pasos para documentos estáticos; salta de fila a partir de cinco."""
    s, y = titulo_figura(titulo, 16, 24)
    cols = len(pasos) if len(pasos) <= 4 else (len(pasos) + 1) // 2
    pos, y = rejilla([f"{i}. {t}" for i, t in enumerate(pasos, 1)], cols, y + 4, 18, 400, margen=14, hueco=16, minimo=72)
    for x, yy, w, h, ls in pos:
        s += caja(x, yy, w, h, color) + centrado(x + w / 2, yy + h / 2, ls, 18, "#fff")
    return svg(960, y + 4, titulo, desc, s)


def tarjetas(titulo, items):
    """Una tarjeta por colección con su número de entradas."""
    s, y = titulo_figura(titulo, 18, 28)
    y += 4
    colores = ["#1d4ed8", "#6d28d9", "#be185d", "#0f766e", "#b45309", "#334155", "#4d7c0f", "#9a3412"]
    cols = 3 if len(items) % 4 == 1 else 4
    w = (920 - 16 * (cols - 1)) / cols
    for f_ in range(0, len(items), cols):
        fila = [envolver(t, w - 24, 19, 700) for t, _ in items[f_:f_ + cols]]
        h = max(alto(ls, 19, 0) for ls in fila) + 100
        for j, ((_, n), ls) in enumerate(zip(items[f_:f_ + cols], fila)):
            x, color = round(20 + j * (w + 16), 1), colores[(f_ + j) % len(colores)]
            s += caja(x, y, round(w, 1), h, color, rx=14) + texto(x + w / 2, y + 50, c.num(n), 38, "#fff", 700)
            s += texto(x + w / 2, y + 74, "entradas", 16, "#e2e8f0") + centrado(x + w / 2, y + 88 + (h - 100) / 2, ls, 19, "#fff", 700)
        y += h + 16
    return svg(960, y + 4, titulo, "; ".join(f"{t}: {n} entradas" for t, n in items), s)
