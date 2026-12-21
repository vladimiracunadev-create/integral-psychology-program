"""Construye el currículo, las figuras y los documentos derivados desde data/.

Uso: python3 scripts/construir.py
"""
import collections
import csv
import io
import re

import comun as c
import figuras as f
from docs_figuras import FIGURAS
from rutas_def import EXTRA, RUTAS

NIVEL_ICONO = {"ROBUSTA": "🟢", "CONSISTENTE": "🔵", "EMERGENTE": "🟡", "EN-DEBATE": "🟠", "HISTÓRICA": "🟤",
               "PSEUDOCIENCIA": "🔴", "PRÁCTICA-PROFESIONAL": "🟣", "MARCO-NORMATIVO": "⚫"}
FUERA = {"data/ESPECIFICACION.md"}
MARCA_I, MARCA_F = "<!-- cabecera:inicio -->", "<!-- cabecera:fin -->"


def cifras():
    bs = c.programa()
    ms = c.modulos(bs)
    return str(len(bs)), str(len(ms)), c.num(sum(len(m["clases"]) for m in ms))


B, M, N = cifras()


def cabecera(ruta, titulo):
    r = lambda d: c.rel(d, ruta)
    chip = lambda a, b, col, d: f"[![{a}](https://img.shields.io/badge/{a}-{b}-{col}?style=flat-square)]({r(d)})"
    return "\n".join([
        MARCA_I, '<div align="center">', "", f"# {titulo}", "",
        f"**{c.NOMBRE} · {B} bloques · {M} módulos · {N} clases**", "",
        " ".join([chip("versión", c.VERSION, "e67e22", "CHANGELOG.md"), chip("clases", N, "1d4ed8", "curriculum/INDEX.md"),
                  chip("módulos", M, "7c3aed", "curriculum/INDEX.md"), chip("contenido", "CC%20BY--NC--SA%204.0", "3fb950", "LICENSE-CONTENT.md")]), "",
        " · ".join(f"[{t}]({r(d)})" for t, d in [("🏠 Inicio", "README.md"), ("📋 Clases", "curriculum/INDEX.md"), ("🧭 Rutas", "rutas/README.md"),
                                               ("📖 Docs", "docs/README.md"), ("📚 Glosario", "glosario/README.md"), ("❓ FAQ", "docs/PREGUNTAS_FRECUENTES.md")]),
        "", "</div>", "", "---", MARCA_F, ""])


def pie(ruta):
    r = lambda d: c.rel(d, ruta)
    return ("\n---\n\n<sub>Material educativo. No reemplaza una carrera, habilitación profesional, supervisión ni atención clínica. "
            f"[Seguridad y ayuda]({r('docs/SEGURIDAD_Y_LIMITES.md')}) · [Política de fuentes]({r('fuentes/POLITICA_DE_FUENTES.md')})</sub>\n")


def pagina(ruta, titulo, cuerpo):
    c.escribir(ruta, cabecera(ruta, titulo) + "\n" + cuerpo.strip() + "\n" + pie(ruta))


def lista(items):
    return "\n".join(f"- {i}" for i in items)


def enlaces(x):
    """DOI y URL comprobados de una fuente, como enlaces Markdown."""
    url = lambda u: u.replace("(", "%28").replace(")", "%29")
    res = []
    if x.get("doi"):
        res.append(f"[DOI {x['doi']}](https://doi.org/{url(x['doi'])})")
    if x.get("url"):
        res.append(f"[enlace]({url(x['url'])})")
    return " · ".join(res)


def estado(x):
    return f"✅ {enlaces(x)}" if x.get("verificada") else "⏳ por verificar"


def referencia(x, marcar):
    return f"{x['autor']} ({x['anio']}). *{x['titulo']}*." + (f" {estado(x)}" if marcar else "")


def revisada(p):
    """El módulo ya pasó por la comprobación de referencias (al menos una está marcada)."""
    return any(x.get("verificada") for x in p["fuentes"])


def clase(m, cl, ant, sig):
    p, ruta = m["datos"], cl["ruta"]
    r = lambda d: c.rel(d, ruta)
    b = m["bloque"]
    nav = " · ".join(x for x in [
        f"[← {ant['id']}]({r(ant['ruta'])})" if ant else "",
        f"[⬆ Módulo {m['code']}]({r(m['dir'] + '/README.md')})", f"[📘 Bloque {b['num']}]({r(b['pagina'])})",
        f"[{sig['id']} →]({r(sig['ruta'])})" if sig else ""] if x)
    previo = ant if ant and ant["ruta"].startswith(m["dir"] + "/") else None
    k = [t for t, _ in cl["conceptos"]]
    ficha = f"assets/clases/{cl['id']}.svg"
    c.escribir(ficha, f.mapa_clase(m, cl))
    preg = "\n\n".join(f"**{i}. {q}**" for i, (q, _) in enumerate(cl["autoevaluacion"], 1))
    resp = "\n".join(f"{i}. {a}" for i, (_, a) in enumerate(cl["autoevaluacion"], 1))
    fuentes = lambda tipos: lista(referencia(x, revisada(p)) for x in p["fuentes"] if x["tipo"].split()[0] in tipos)
    prim = fuentes({"primaria"}) or "- Sin fuente primaria asignada a este módulo: pendiente de verificación."
    otras = fuentes({"revisión", "metaanálisis", "manual", "guía"}) or "- Pendiente de verificación."
    politica = f"[política de fuentes]({r('fuentes/POLITICA_DE_FUENTES.md')})"
    if revisada(p):
        aviso = (f"✅ significa **referencia comprobada** (la obra existe y sus datos coinciden) y ⏳ pendiente, según la {politica}. "
                 "No equivale a clase verificada: el texto no está cotejado frase por frase y la etiqueta de evidencia no se ha revisado. "
                 "Estado de la clase: guía de estudio desarrollada; faltan el análisis de estudio clásico e investigación contemporánea y la revisión experta.")
    else:
        aviso = (f"Referencias de partida **por verificar** según la {politica}. Estado de la clase: guía de estudio desarrollada; "
                 "faltan el análisis de estudio clásico e investigación contemporánea con cita verificada y la revisión experta.")
    cuerpo = f"""
**Módulo {m['code']} · {m['nombre']}** · clase {cl['pos']}/{len(m['clases'])} · {NIVEL_ICONO[cl['nivel']]} `{cl['nivel']}`

{nav}

![Mapa conceptual de la clase {cl['id']}]({r(ficha)})

## ❓ Pregunta central

> {cl['pregunta']}

## 🎯 Objetivos de aprendizaje

Al terminar la clase podrás:

1. Explicar con tus palabras *{k[0]}* y *{k[1]}*.
2. Distinguir *{k[2]}* de *{k[3]}* en un ejemplo nuevo.
3. Valorar qué apoya y qué limita lo que se afirma sobre este tema.
4. Aplicarlo en el ejercicio de la clase y justificar tu decisión.

**Prerrequisitos:** {f"[clase {previo['id']} · {previo['titulo']}]({r(previo['ruta'])})" if previo else "ninguno dentro del módulo."}

## 📖 Desarrollo

{cl['explicacion']}

## 🕰️ Contexto histórico

{cl['contexto']}

## 🧩 Conceptos y definiciones

| Concepto | Definición |
|---|---|
""" + "\n".join(f"| **{c.celda(t)}** | {c.celda(d)} |" for t, d in cl["conceptos"]) + f"""

## 🔬 Evidencia

| ✅ A favor | ⚠️ Límites y controversia |
|---|---|
| {c.celda(cl['evidencia_favor'])} | {c.celda(cl['limites'])} |

**Debate de fondo del módulo:** {p['debate_central']}

## 🗂️ Caso desarrollado

> **FICTICIO.** {cl['caso']}

## 🛠️ Práctica guiada y ejercicio autónomo

1. Escribe en una frase tu respuesta inicial a la pregunta central.
2. Marca en el caso dónde aparecen *{k[0]}* y *{k[2]}*.
3. Busca una explicación alternativa y qué dato la distinguiría.
4. **Ejercicio:** {cl['practica']}
5. Vuelve a tu respuesta inicial y anota qué cambió y por qué.

## 🚫 Mito frecuente

> **Se dice:** {cl['mito']}
>
> **En realidad:** {cl['correccion']}

## 📝 Autoevaluación

{preg}

<details>
<summary><b>Ver solución razonada</b></summary>

{resp}

</details>

## 📊 Evaluación aplicada

| Criterio | Peso | Logrado cuando… |
|---|---:|---|
| Comprensión | 25% | defines los conceptos sin copiar la tabla |
| Evidencia | 25% | separas lo que está respaldado de lo que sigue en debate |
| Aplicación | 30% | el ejercicio produce el entregable pedido |
| Límites | 20% | indicas qué no puede concluirse y qué requiere un profesional |

## 📚 Fuentes del módulo

**Primarias**

{prim}

**Revisiones, manuales y guías**

{otras}

> {aviso}

## 🔗 Conexiones

- **Anterior:** {f"[{ant['id']} · {ant['titulo']}]({r(ant['ruta'])})" if ant else "—"}
- **Siguiente:** {f"[{sig['id']} · {sig['titulo']}]({r(sig['ruta'])})" if sig else "—"}
- **Módulo:** [{m['nombre']}]({r(m['dir'] + '/README.md')})

## 🛡️ Límites profesionales y seguridad

Este contenido sirve para estudiar. No permite diagnosticar, tratar ni evaluar a nadie. Si tú u otra persona están en riesgo, consulta [ayuda inmediata]({r('docs/SEGURIDAD_Y_LIMITES.md')}).

{nav}
"""
    pagina(ruta, f"Clase {cl['id']} — {cl['titulo']}", cuerpo)


def modulo(m, todos):
    ruta = m["dir"] + "/README.md"
    r = lambda d: c.rel(d, ruta)
    b, p = m["bloque"], m["datos"]
    i = todos.index(m)
    c.escribir(f"assets/modulos/{m['code']}.svg", f.cabecera_modulo(m))
    c.escribir(f"assets/modulos/{m['code']}-recorrido.svg", f.recorrido(m))
    nav = " · ".join(x for x in [
        f"[← Módulo {todos[i - 1]['code']}]({r(todos[i - 1]['dir'] + '/README.md')})" if i else "",
        f"[📘 Bloque {b['num']}]({r(b['pagina'])})", f"[📋 Índice]({r('curriculum/INDEX.md')})",
        f"[Módulo {todos[i + 1]['code']} →]({r(todos[i + 1]['dir'] + '/README.md')})" if i + 1 < len(todos) else ""] if x)
    clases = "\n".join(
        f"- **[{cl['id']} · {cl['titulo']}]({cl['pos']:02d}.md)** {NIVEL_ICONO[cl['nivel']]} — {cl['pregunta']}" if cl["escrita"]
        else f"- {cl['id']} · {cl['titulo']} — *por redactar*" for cl in m["clases"])
    cuerpo = (f"![Módulo {m['code']}]({r(f'assets/modulos/{m['code']}.svg')})\n\n**Bloque {b['num']} · {b['nombre']}** · {len(m['clases'])} clases\n\n{nav}\n\n"
              f"## 📌 Contenido\n\n{m['contenido']}.\n\n")
    if p:
        cuerpo += (f"## 🎯 Objetivo\n\n{p['objetivo']}\n\n## 📖 De qué trata\n\n" + "\n\n".join(p["de_que_trata"])
                   + f"\n\n## 🧭 Por qué está en ese lugar\n\n{p['por_que_aqui']}\n\n## 🧰 Antes de empezar\n\n{p['antes_de_empezar']}\n\n")
    cuerpo += f"## 🔎 Clase por clase\n\n![Recorrido de las clases]({r(f'assets/modulos/{m['code']}-recorrido.svg')})\n\n{clases}\n"
    if p:
        lab, caso, marcar = p["laboratorio"], p["caso"], revisada(p)
        glos = "\n".join(f"| **{c.celda(g['termino'])}** | {c.celda(g['tecnica'])} | {c.celda(g['simple'])} |" for g in p["glosario"])
        tabla = "| Autor | Año | Obra | Tipo |" + (" Referencia |" if marcar else "") + "\n|---|---:|---|---|" + ("---|" if marcar else "") + "\n"
        tabla += "\n".join(f"| {c.celda(x['autor'])} | {x['anio']} | *{c.celda(x['titulo'])}* | {x['tipo']} |"
                           + (f" {estado(x)} |" if marcar else "") for x in p["fuentes"])
        cuerpo += (f"\n## ⚖️ Debate central\n\n{p['debate_central']}\n\n## ⚠️ Errores frecuentes\n\n{lista(p['errores_frecuentes'])}\n\n"
                   f"## 🧪 Laboratorio: {lab['titulo']}\n\n{lab['proposito']}\n\n" + "\n".join(f"{k}. {s}" for k, s in enumerate(lab["pasos"], 1))
                   + f"\n\n**Entregable:** {lab['entregable']}\n\n## 🗂️ Caso del módulo: {caso['titulo']}\n\n> **FICTICIO.** {caso['situacion']}\n\n"
                   f"**Análisis.** {caso['analisis']}\n\n**Contracaso.** {caso['contracaso']}\n\n## 📚 Glosario del módulo\n\n"
                   f"| Término | Definición técnica | En palabras simples |\n|---|---|---|\n{glos}\n\n"
                   f"## 🏛️ Fuentes de partida{'' if marcar else ' (por verificar)'}\n\n{tabla}\n")
    else:
        cuerpo += "\n> Módulo **en preparación**: tiene definidos sus títulos; las clases, fuentes, laboratorio y caso están por redactar.\n"
    pagina(ruta, f"Módulo {m['code']} · {m['nombre']}", cuerpo + f"\n{nav}\n")


def tabla_modulos(b, desde):
    return "| Módulo | Contenido | Clases |\n|---|---|---:|\n" + "\n".join(
        f"| [{m['code']} {m['nombre']}]({c.rel(m['dir'] + '/README.md', desde)}) | {m['contenido']}{'' if m['datos'] else ' *(en preparación)*'} | {len(m['clases'])} |"
        for m in b["modulos"])


def bloques(bs):
    for b in bs:
        ruta = b["pagina"]
        c.escribir(f"assets/bloques/{b['num']:02d}.svg", f.bloque(b))
        cuerpo = (f"![Bloque {b['num']}]({c.rel(f'assets/bloques/{b['num']:02d}.svg', ruta)})\n\n## 📖 De qué trata\n\n{b['desc']}\n\n"
                  f"## 🧱 Módulos del bloque\n\n{tabla_modulos(b, ruta)}\n")
        pagina(ruta, f"Bloque {b['num']} · {b['nombre']}", cuerpo)


def indice(bs):
    ruta = "curriculum/INDEX.md"
    cuerpo = "![Mapa del programa](../assets/mapa-programa.svg)\n"
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(["clase", "bloque", "modulo", "titulo", "pregunta", "estado", "evidencia", "archivo"])
    for b in bs:
        cuerpo += f"\n## [Bloque {b['num']} · {b['nombre']}]({c.rel(b['pagina'], ruta)})\n"
        for m in b["modulos"]:
            cuerpo += (f"\n<details>\n<summary><b>{m['code']} {m['nombre']}</b> — {len(m['clases'])} clases</summary>\n\n"
                       f"[Abrir el módulo]({c.rel(m['dir'] + '/README.md', ruta)})\n\n"
                       + "\n".join(f"- [{cl['id']} · {cl['titulo']}]({c.rel(cl['ruta'], ruta)})" if cl["escrita"]
                                    else f"- {cl['id']} · {cl['titulo']} *(por redactar)*" for cl in m["clases"]) + "\n\n</details>\n")
            for cl in m["clases"]:
                w.writerow([cl["id"], b["nombre"], m["nombre"], cl["titulo"], cl.get("pregunta", ""),
                            "GUIA_DESARROLLADA" if cl["escrita"] else "PLANIFICADA", cl.get("nivel", ""), cl["ruta"] or ""])
    pagina(ruta, "Índice de clases", cuerpo)
    c.escribir("curriculum/manifest.csv", out.getvalue())


def glosario(bs):
    filas = []
    for b in bs:
        nombre = f"bloque-{b['num']:02d}.md"
        ruta = f"glosario/{nombre}"
        terminos = sorted(((g, m) for m in b["modulos"] if m["datos"] for g in m["datos"]["glosario"]), key=lambda x: c.slug(x[0]["termino"]))
        if not terminos:
            continue
        cuerpo = f"![Bloque {b['num']}](../assets/bloques/{b['num']:02d}.svg)\n\n| Término | Definición técnica | En palabras simples | Módulo |\n|---|---|---|---|\n"
        cuerpo += "\n".join(f"| **{c.celda(g['termino'])}** | {c.celda(g['tecnica'])} | {c.celda(g['simple'])} | [{m['code']}]({c.rel(m['dir'] + '/README.md', ruta)}) |" for g, m in terminos)
        pagina(ruta, f"Glosario · Bloque {b['num']} — {b['nombre']}", cuerpo)
        filas.append(f"| [Bloque {b['num']}]({nombre}) | {b['nombre']} |")
    pagina("glosario/README.md", "Glosario maestro", """
![Cómo usar el glosario](../assets/docs/glosario.svg)

Cada término trae una definición técnica, una versión accesible y el módulo donde se estudia. Se organiza por bloque porque un mismo término puede cambiar de sentido según el área. Los módulos en preparación todavía no aportan términos.

## Glosarios por bloque

| Glosario | Área |
|---|---|
""" + "\n".join(filas) + """

## Cómo estudiarlo

1. Tapa la columna técnica y reconstruye el término desde la versión simple.
2. Escribe un ejemplo propio y un contraejemplo.
3. Anota con qué término vecino se confunde.
4. Repasa a los 7 y a los 30 días.
""")
    c.escribir("assets/docs/glosario.svg", f.banda("Cómo usar el glosario", ["Lee la versión simple", "Pasa a la técnica", "Crea un ejemplo", "Crea un contraejemplo", "Repasa"], "Cinco pasos de estudio."))


def colecciones(bs):
    """Casos, laboratorios y evaluaciones: un documento por bloque y un índice."""
    conf = {
        "casos": ("Casos y contracasos", "Del relato a la conclusión prudente", ["Lee la situación", "Formula hipótesis", "Busca alternativas", "Contrasta con el contracaso", "Declara límites"],
                  "Todos los casos son **ficticios**. Sirven para razonar y nunca para diagnosticar a una persona real."),
        "laboratorios": ("Laboratorios", "Ciclo de un laboratorio", ["Pregunta", "Diseño", "Datos o material", "Análisis", "Entregable", "Réplica"],
                         "Se trabaja con datos inventados, públicos o simulados. No se recogen datos de personas sin consentimiento y revisión ética."),
        "evaluaciones": ("Evaluaciones", "Tipos de evaluación a lo largo del programa", ["Diagnóstica", "Formativa", "Sumativa", "Aplicada", "Acumulativa", "Proyecto integrador"],
                         "Se evalúa transferencia y razonamiento, no solo memoria. Para aprobar se requiere 70/100 y ningún error crítico de seguridad, ética o fuentes."),
    }
    for carpeta, (titulo, diag, pasos, intro) in conf.items():
        c.escribir(f"assets/docs/{carpeta}.svg", f.banda(diag, pasos, diag))
        indice_ = []
        for b in bs:
            escritos = [m for m in b["modulos"] if m["datos"]]
            if not escritos:
                continue
            nombre = f"bloque-{b['num']:02d}.md"
            ruta = f"{carpeta}/{nombre}"
            cuerpo = f"![{diag}](../assets/docs/{carpeta}.svg)\n\n{intro}\n"
            for m in escritos:
                p = m["datos"]
                escritas = [cl for cl in m["clases"] if cl["escrita"]]
                cuerpo += f"\n## Módulo {m['code']} · [{m['nombre']}]({c.rel(m['dir'] + '/README.md', ruta)})\n\n"
                if carpeta == "casos":
                    k = p["caso"]
                    cuerpo += f"### {k['titulo']}\n\n> **FICTICIO.** {k['situacion']}\n\n**Análisis.** {k['analisis']}\n\n**Contracaso.** {k['contracaso']}\n"
                elif carpeta == "laboratorios":
                    k = p["laboratorio"]
                    cuerpo += f"### {k['titulo']}\n\n{k['proposito']}\n\n" + "\n".join(f"{i}. {s}" for i, s in enumerate(k["pasos"], 1)) + f"\n\n**Entregable:** {k['entregable']}\n"
                else:
                    cuerpo += (f"| Momento | Actividad |\n|---|---|\n| Diagnóstica | {c.celda(escritas[0]['autoevaluacion'][0][0])} |\n"
                               f"| Formativa | Autoevaluaciones de las clases del módulo |\n"
                               f"| Aplicada | [{c.celda(escritas[-2]['titulo'])}]({c.rel(escritas[-2]['ruta'], ruta)}) |\n"
                               f"| Integradora | [{c.celda(escritas[-1]['titulo'])}]({c.rel(escritas[-1]['ruta'], ruta)}) |\n"
                               f"| Entregable | {c.celda(p['laboratorio']['entregable'])} |\n")
            pagina(ruta, f"{titulo} · Bloque {b['num']} — {b['nombre']}", cuerpo)
            indice_.append(f"| [Bloque {b['num']}]({nombre}) | {b['nombre']} |")
        pagina(f"{carpeta}/README.md", titulo, f"![{diag}](../assets/docs/{carpeta}.svg)\n\n{intro}\n\n## Cómo se organiza\n\nUn documento por bloque, con una sección por cada módulo redactado.\n\n| Documento | Área |\n|---|---|\n" + "\n".join(indice_)
               + "\n\n## Rúbrica común\n\n| Criterio | Peso |\n|---|---:|\n| Comprensión | 25% |\n| Uso de evidencia | 25% |\n| Aplicación | 30% |\n| Límites y ética | 20% |")


def rutas(bs):
    todos = c.modulos(bs)
    por_parte = {m["datos"]["parte"]: m for m in todos if m["datos"]}
    por_nombre = {m["nombre"]: m for m in todos}
    filas = []
    for nombre, para_que, nums, producto in RUTAS:
        s = c.slug(nombre)
        sub = [por_parte[n] for n in nums] + [por_nombre[x] for x in EXTRA.get(nombre, [])]
        sub.sort(key=todos.index)
        ruta = f"rutas/{s}.md"
        c.escribir(f"assets/rutas/{s}.svg", f.ruta(nombre, sub))
        cuerpo = (f"![Ruta {nombre}](../assets/rutas/{s}.svg)\n\n## 🎯 Para qué sirve\n\n{para_que}\n\n## 🧭 Recorrido\n\n"
                  "| Paso | Módulo | Contenido |\n|---:|---|---|\n")
        cuerpo += "\n".join(f"| {i} | [{m['code']} {m['nombre']}]({c.rel(m['dir'] + '/README.md', ruta)}) | {m['contenido']}{'' if m['datos'] else ' *(en preparación)*'} |" for i, m in enumerate(sub, 1))
        cuerpo += (f"\n\n## 🏁 Proyecto final de la ruta\n\n{producto}\n\n## ⚠️ Límite profesional\n\n"
                   "Completar la ruta no habilita para ejercer. Las funciones profesionales exigen título, registro cuando corresponda y supervisión.")
        pagina(ruta, f"Ruta · {nombre}", cuerpo)
        filas.append(f"| [{nombre}]({s}.md) | {para_que} |")
    c.escribir("assets/docs/rutas.svg", f.banda("Cómo elegir una ruta", ["Tronco común: método y estadística", "Elige tu interés", "Sigue el orden", "Entrega cada laboratorio", "Proyecto final"], "Cinco pasos."))
    pagina("rutas/README.md", "Rutas de aprendizaje", "![Cómo elegir una ruta](../assets/docs/rutas.svg)\n\nCada ruta referencia módulos del programa, sin duplicar clases. Todas comienzan por fundamentos, método y estadística.\n\n| Ruta | Para qué sirve |\n|---|---|\n" + "\n".join(filas))


def fuentes(bs):
    ruta = "fuentes/BIBLIOGRAFIA.md"
    c.escribir("assets/docs/bibliografia.svg", f.banda("Jerarquía de fuentes", ["Fuentes primarias", "Revisiones y metaanálisis", "Guías y organismos", "Manuales académicos"], "Orden de prioridad."))
    cuerpo = ("![Jerarquía](../assets/docs/bibliografia.svg)\n\nObras de partida por módulo. ✅ indica una referencia comprobada (con DOI o URL); las demás siguen **por verificar**. "
              "Una referencia comprobada no implica que cada afirmación de las clases esté cotejada con ella.\n")
    for m in c.modulos(bs):
        if m["datos"]:
            cuerpo += f"\n## {m['code']} · [{m['nombre']}]({c.rel(m['dir'] + '/README.md', ruta)})\n\n" + lista(
                f"{referencia(x, False)} — {x['tipo']} — {estado(x)}" for x in m["datos"]["fuentes"]) + "\n"
    pagina(ruta, "Bibliografía de partida", cuerpo)


def programa(bs):
    ruta = "docs/PROGRAMA.md"
    cuerpo = ("![Recorrido del programa](../assets/docs/programa.svg)\n\nBloques, módulos y títulos de todas las clases. "
              "Los módulos y clases *por redactar* tienen definido su título y todavía no tienen guía de estudio.\n")
    for b in bs:
        cuerpo += f"\n## Bloque {b['num']} · {b['nombre']}\n\n{b['desc']}\n"
        for m in b["modulos"]:
            cuerpo += f"\n### [{m['code']} {m['nombre']}]({c.rel(m['dir'] + '/README.md', ruta)})\n\n{m['contenido']}.\n\n"
            if m["datos"]:
                cuerpo += f"**Debate central:** {m['datos']['debate_central']}\n\n"
            cuerpo += "\n".join(f"{cl['pos']}. {cl['titulo']}" + ("" if cl["escrita"] else " *(por redactar)*") for cl in m["clases"]) + "\n"
    pagina(ruta, "Programa académico", cuerpo)


def estado_contenido(bs):
    ruta = "docs/ESTADO.md"
    ms = c.modulos(bs)
    cuerpo = ("![Del borrador a la clase completa](../assets/docs/estado.svg)\n\nEsta página se calcula desde los datos al construir.\n\n"
              "## Qué significa hoy cada cosa\n\n- Los módulos **redactados** tienen guías de clase escritas con asistencia de IA, sin revisión experta.\n"
              "- Las clases **por redactar** solo tienen título.\n- Ninguna clase tiene sus afirmaciones cotejadas una por una.\n"
              "- Las etiquetas de evidencia son provisionales.\n\n## Estado por módulo\n\n| Módulo | Nombre | Clases redactadas | Referencias comprobadas |\n|---|---|---|---|\n")
    for m in ms:
        if m["datos"]:
            pendientes = any(not cl["escrita"] for cl in m["clases"])
            refs = sum(bool(x.get("verificada")) for x in m["datos"]["fuentes"])
            clases_ = "En parte" if pendientes else "Sí"
            refs_ = "Sí" if refs == len(m["datos"]["fuentes"]) else ("En parte" if refs else "No")
        else:
            clases_, refs_ = "No", "—"
        cuerpo += f"| {m['code']} | [{m['nombre']}]({c.rel(m['dir'] + '/README.md', ruta)}) | {clases_} | {refs_} |\n"
    pagina(ruta, "Estado del contenido", cuerpo)


GRUPOS_RUTAS = [("🧱 Base e investigación", [("🔬", "Investigación y psicometría"), ("🧠", "Cognitiva y experimental"), ("🧬", "Neuropsicología")]),
                ("🩺 Clínica y salud", [("🛋️", "Clínica"), ("❤️", "Salud"), ("🚨", "Crisis y emergencias")]),
                ("🌱 Ciclo vital y educación", [("🧒", "Desarrollo"), ("🎓", "Educacional"), ("🧓", "Gerontología")]),
                ("💼 Trabajo, consumo y rendimiento", [("🏢", "Organizacional y RR. HH."), ("🛒", "UX y consumidor"), ("🏅", "Deporte")]),
                ("⚖️ Justicia y sociedad", [("⚖️", "Forense y jurídica"), ("👥", "Social"), ("🤝", "Comunitaria")]),
                ("💻 Tecnología", [("🤖", "Psicología computacional e IA")])]


def reemplazar(t, marca, cuerpo):
    ini, fin = f"<!-- {marca}:inicio -->", f"<!-- {marca}:fin -->"
    antes, resto = t.split(ini)
    return antes + ini + "\n" + cuerpo + "\n" + fin + resto.split(fin)[1]


def readme(bs):
    """Escribe en el README las cifras, los bloques, los módulos y las rutas."""
    ruta = c.RAIZ / "README.md"
    t = ruta.read_text(encoding="utf-8")
    ms = c.modulos(bs)
    total = c.num(sum(len(m["clases"]) for m in ms))
    t = reemplazar(t, "cifras", f"## **{total} clases · {len(ms)} módulos · {len(bs)} bloques**\n\n"
                   f"[![Clases](https://img.shields.io/badge/clases-{total}%20·%20{len(ms)}%20módulos-1d4ed8?style=for-the-badge)](curriculum/INDEX.md)")
    filas = "\n".join(f"| **{b['num']}** · {b['nombre']} | {b['modulos'][0]['code']} a {b['modulos'][-1]['code']} | {sum(len(m['clases']) for m in b['modulos'])} | [📘 Bloque {b['num']}]({b['pagina']}) |" for b in bs)
    t = reemplazar(t, "bloques", "| Bloque | Módulos | Clases | Guía navegable |\n|---|:-:|:-:|---|\n" + filas)
    filas = "\n".join(f"| {m['code']} | **[{m['nombre']}]({m['dir']}/README.md)**<br><sub>{m['contenido']}</sub> | {m['bloque']['num']} | {len(m['clases'])} | "
                      f"{sum(cl['escrita'] for cl in m['clases'])}/{len(m['clases'])} con guía |" for m in ms)
    t = reemplazar(t, "modulos", "| # | Módulo | Bloque | Clases | Cobertura |\n|:-:|---|:-:|:-:|---|\n" + filas)
    por_parte = {m["datos"]["parte"]: m for m in ms if m["datos"]}
    por_nombre = {m["nombre"]: m for m in ms}
    definidas = {r[0]: r for r in RUTAS}
    assert sorted(n for _, g_ in GRUPOS_RUTAS for _, n in g_) == sorted(definidas), "rutas sin agrupar"
    orden = {m["code"]: i for i, m in enumerate(ms)}
    cuerpo = ""
    for grupo, lista_ in GRUPOS_RUTAS:
        cuerpo += f"\n### {grupo}\n\n"
        for icono, nombre in lista_:
            _, para_que, nums, _ = definidas[nombre]
            sub = sorted([por_parte[n] for n in nums] + [por_nombre[x] for x in EXTRA.get(nombre, [])], key=lambda m: orden[m["code"]])
            cuerpo += f"- {icono} **[{nombre}](rutas/{c.slug(nombre)}.md)** → Módulos {', '.join(m['code'] for m in sub)} · {para_que[0].lower() + para_que[1:]}\n"
    t = reemplazar(t, "rutas", cuerpo)
    ruta.write_text(t, encoding="utf-8")


def estaticos():
    """Pone cabecera y pie comunes a los documentos escritos a mano (bloques marcados)."""
    n = 0
    for p in sorted(c.RAIZ.rglob("*.md")):
        ruta = p.relative_to(c.RAIZ).as_posix()
        t = p.read_text(encoding="utf-8")
        if ruta in FUERA or ruta.startswith(".") or not t.startswith("<!-- doc:"):
            continue
        titulo = re.match(r"<!-- doc: (.+?) -->", t).group(1)
        resto = t.split("\n", 1)[1]
        if MARCA_F in resto:
            resto = resto.split(MARCA_F, 1)[1]
        resto = resto.split("\n---\n\n<sub>Material educativo.")[0]
        c.escribir(ruta, f"<!-- doc: {titulo} -->\n" + cabecera(ruta, titulo) + "\n" + resto.strip() + "\n" + pie(ruta))
        n += 1
    return n


def main():
    bs = c.programa()
    mods = c.modulos(bs)
    escritas = [(m, cl) for m in mods for cl in m["clases"] if cl["escrita"]]
    for carpeta in ["curriculum", "assets/docs", "assets/rutas", "assets/clases", "assets/modulos", "assets/bloques", "glosario", "casos", "laboratorios", "evaluaciones"]:
        for viejo in (c.RAIZ / carpeta).rglob("*"):
            if viejo.is_file():
                viejo.unlink()
    c.escribir("assets/portada.svg", f.portada(bs))
    c.escribir("assets/mapa-programa.svg", f.mapa_programa(bs))
    c.escribir("assets/flujo-clase.svg", f.flujo())
    c.escribir("assets/evidencia.svg", f.escala_evidencia(collections.Counter(cl["nivel"] for _, cl in escritas)))
    for m in mods:
        modulo(m, mods)
    for i, (m, cl) in enumerate(escritas):
        clase(m, cl, escritas[i - 1][1] if i else None, escritas[i + 1][1] if i + 1 < len(escritas) else None)
    bloques(bs)
    indice(bs)
    glosario(bs)
    colecciones(bs)
    rutas(bs)
    fuentes(bs)
    programa(bs)
    estado_contenido(bs)
    readme(bs)
    for nombre, (titulo, pasos) in FIGURAS.items():
        c.escribir(f"assets/docs/{nombre}.svg", f.banda(titulo, pasos, f"{titulo}: " + ", ".join(pasos)))
    print(f"{len(bs)} bloques, {len(mods)} módulos, {sum(len(m['clases']) for m in mods)} clases ({len(escritas)} redactadas), {estaticos()} documentos estáticos")


if __name__ == "__main__":
    main()
