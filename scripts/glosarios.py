"""Glosarios: se generan a partir de los módulos redactados y de data/glosario/."""
import unicodedata

import comun as c
import figuras as f

# archivo de datos → columnas
FUENTES = {"ampliacion": 4, "clinico": 3, "metodo": 3, "siglas": 3, "autores": 3, "confusiones": 3, "bilingue": 3}

AVISO = "> ⚠️ **Material de estudio, no es fuente.** Las definiciones orientan la lectura y aún no las ha revisado una persona experta del área. Para citar, acude a la obra o al manual original.\n"


def leer(nombre):
    lineas = (c.RAIZ / "data" / "glosario" / f"{nombre}.txt").read_text(encoding="utf-8").splitlines()
    return [[x.strip() for x in l.split("|")] for l in lineas if l.strip() and not l.startswith("#")]


def letra(t):
    a = unicodedata.normalize("NFD", t.strip())[0].upper()
    return a if a.isalpha() and a.isascii() else "#"


def orden(t):
    return c.slug(t)


def terminos(bs):
    """Términos generales: uno por concepto, con todos los módulos que lo estudian."""
    mods = [m for b in bs for m in b["modulos"]]
    por_nombre = {m["nombre"]: m for m in mods}
    res = {}

    def sumar(t, simple, tecnica, m):
        e = res.setdefault(orden(t), {"termino": t, "simple": simple, "tecnica": tecnica, "modulos": []})
        if m not in e["modulos"]:
            e["modulos"].append(m)

    for m in mods:
        for g in (m["datos"] or {}).get("glosario", []):
            sumar(g["termino"], g["simple"], g["tecnica"], m)
    for t, mod, simple, tecnica in leer("ampliacion"):
        sumar(t, simple, tecnica, por_nombre[mod])
    return [res[k] for k in sorted(res)]


def punto(t):
    t = t.strip()
    return t if not t or t[-1] in ".?!" else t + "."


def por_letras(items, clave, dibujar):
    """Índice alfabético y una sección por letra."""
    grupos = {}
    for it in sorted(items, key=lambda x: orden(clave(x))):
        grupos.setdefault(letra(clave(it)), []).append(it)
    idx = " · ".join(f"[{l}](#{l.lower()})" for l in grupos)
    return idx + "\n\n" + "\n\n".join(f"## {l}\n\n{dibujar(g)}\n\n[↑ Volver al índice de letras](#indice)" for l, g in grupos.items())


def tabla(cabeceras, filas):
    return ("| " + " | ".join(cabeceras) + " |\n" + "|---" * len(cabeceras) + "|\n"
            + "\n".join("| " + " | ".join(c.celda(v) for v in fila) + " |" for fila in filas))


def generar(bs, pagina):
    gen = terminos(bs)

    def enlaces(ms, ruta):
        return " · ".join(f"[{m['code']}]({c.rel(m['dir'] + '/README.md', ruta)})" for m in ms)

    paginas = []  # (archivo, icono, título, para quién, qué contiene, entradas)

    def alta(archivo, icono, titulo, para, que, n, intro, cuerpo):
        ruta = f"glosario/{archivo}"
        paginas.append((archivo, icono, titulo, para, que, n))
        pagina(ruta, f"{icono} {titulo}",
               f"![Glosarios](../assets/docs/glosario.svg)\n\n[📚 Todos los glosarios](README.md)\n\n{intro}\n\n{AVISO}\n<a id=\"indice\"></a>\n\n{cuerpo}")

    alta("sencillo.md", "📘", "Glosario sencillo", "Quien empieza o viene de otra área", "Cada concepto en lenguaje cotidiano", len(gen),
         "Definiciones cortas y sin tecnicismos. Cada término enlaza al módulo donde se estudia.",
         por_letras(gen, lambda e: e["termino"], lambda g: "\n".join(
             f"- **{e['termino']}:** {punto(e['simple'])} · *Módulo* {enlaces(e['modulos'], 'glosario/sencillo.md')}" for e in g)))
    alta("tecnico.md", "📕", "Glosario técnico", "Estudiantes avanzados y profesionales", "Definición técnica junto a la versión simple", len(gen),
         "La definición precisa de cada concepto, con su versión en palabras simples.",
         por_letras(gen, lambda e: e["termino"], lambda g: "\n\n".join(
             f"### {e['termino']}\n\n{punto(e['tecnica'])}\n\n- **En simple:** {punto(e['simple'])}\n- **Se estudia en:** {enlaces(e['modulos'], 'glosario/tecnico.md')}" for e in g)))

    for archivo, icono, titulo, para, que, nombre, cab, intro in [
        ("clinico.md", "🩺", "Vocabulario clínico", "Quien lee informes o estudia psicopatología", "Signos, síntomas y con qué no confundirlos", "clinico",
         ["Término", "Qué significa", "No confundir con"],
         "Lenguaje descriptivo de signos y síntomas. **No sirve para diagnosticar a nadie:** eso exige una evaluación profesional. Si hay riesgo para alguien, revisa [seguridad y ayuda](../docs/SEGURIDAD_Y_LIMITES.md)."),
        ("metodo.md", "📊", "Glosario de estadística y método", "Quien lee artículos científicos", "Diseño, medición y estadística", "metodo",
         ["Término", "En palabras simples", "Definición técnica"], "Para leer la sección de método y resultados de un estudio."),
        ("autores.md", "🧑‍🏫", "Autores y autoras", "Quien necesita ubicar un nombre", "Tradición y aporte principal", "autores",
         ["Nombre", "Tradición", "Se le estudia por"],
         "Nombres que aparecen con frecuencia. Figurar aquí no implica que toda su obra siga vigente."),
        ("siglas.md", "🔤", "Siglas y abreviaturas", "Cualquier lector", "Instituciones, terapias, técnicas y trastornos", "siglas",
         ["Sigla", "Significa", "Para qué aparece"], "Siglas habituales en textos de psicología."),
        ("ingles.md", "🌐", "Inglés – español", "Quien lee literatura en inglés", "Equivalencias y falsos amigos", "bilingue",
         ["Inglés", "Español", "Nota"], "Traducciones de uso frecuente. Algunas varían entre países hispanohablantes."),
    ]:
        filas = leer(nombre)
        clave = (lambda x: x[0].split()[-1]) if nombre == "autores" else (lambda x: x[0])
        alta(archivo, icono, titulo, para, que, len(filas), intro,
             por_letras(filas, clave, lambda g: tabla(cab, [[f"**{x[0]}**", *x[1:]] for x in g])))

    conf = leer("confusiones")
    alta("confusiones.md", "⚖️", "Conceptos que se confunden", "Quien repasa para una evaluación", "Pares de conceptos y su diferencia", len(conf),
         "Cada fila contrasta dos términos que suelen usarse como si fueran lo mismo.",
         tabla(["Concepto", "Frente a", "La diferencia"], [[f"**{a}**", f"**{b}**", d] for a, b, d in conf]))

    bloques = []
    for b in bs:
        propios = [e for e in gen if any(m["bloque"]["num"] == b["num"] for m in e["modulos"])]
        archivo, ruta = f"bloque-{b['num']:02d}.md", f"glosario/bloque-{b['num']:02d}.md"
        pagina(ruta, f"Glosario · Bloque {b['num']} — {b['nombre']}",
               f"![Bloque {b['num']}](../assets/bloques/{b['num']:02d}.svg)\n\n[📚 Todos los glosarios](README.md)\n\n"
               + tabla(["Término", "Definición técnica", "En palabras simples", "Módulo"],
                       [[f"**{e['termino']}**", e["tecnica"], e["simple"],
                         enlaces([m for m in e["modulos"] if m["bloque"]["num"] == b["num"]], ruta)] for e in propios]))
        bloques.append(f"| [{b['num']}. {b['nombre']}]({archivo}) | {len(propios)} |")

    c.escribir("assets/docs/glosario.svg", f.tarjetas("Los glosarios del programa", [(t, n) for _, _, t, _, _, n in paginas]))
    pagina("glosario/README.md", "📚 Glosarios", f"""
![Los glosarios del programa](../assets/docs/glosario.svg)

Psicología usa varios lenguajes a la vez: el de sus conceptos, el clínico, el estadístico, sus siglas, sus autores y el inglés de la literatura. **Elige según lo que buscas:**

| Glosario | Para quién | Qué contiene | Entradas |
|---|---|---|---:|
""" + "\n".join(f"| {i} [{t}]({a}) | {p} | {q} | {c.num(n)} |" for a, i, t, p, q, n in paginas) + f"""

{AVISO}
## Por bloque

El mismo término puede cambiar de sentido según el área.

| Bloque | Términos |
|---|---:|
""" + "\n".join(bloques) + """

## Cómo estudiarlo

1. Tapa la definición técnica y reconstruye el concepto desde la versión simple.
2. Escribe un ejemplo propio y un contraejemplo.
3. Revisa [los conceptos que se confunden](confusiones.md).
4. Repasa a los 7 y a los 30 días.

## Cómo se mantienen

Las páginas se generan con `python3 scripts/construir.py` desde [`data/partes/`](../data/partes/) y [`data/glosario/`](../data/glosario/); no se editan a mano.
""")


def validar(bs):
    """Errores en data/glosario/."""
    mods = {m["nombre"] for b in bs for m in b["modulos"]}
    previos = {orden(g["termino"]) for p in c.partes() for g in p["glosario"]}
    errores = []
    for nombre, columnas in FUENTES.items():
        vistos = set()
        for fila in leer(nombre):
            if len(fila) != columnas or not all(fila[:2]):
                errores.append(f"glosario/{nombre}: fila incompleta: {fila}")
                continue
            clave = orden(" ".join(fila[:2]) if nombre == "confusiones" else fila[0])
            if clave in vistos or (nombre == "ampliacion" and clave in previos):
                errores.append(f"glosario/{nombre}: repetido: {fila[0]}")
            vistos.add(clave)
            if nombre == "ampliacion" and fila[1] not in mods:
                errores.append(f"glosario/{nombre}: módulo inexistente: {fila[1]}")
    return errores
