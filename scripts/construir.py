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
from rutas_def import RUTAS

NIVEL_ICONO = {"ROBUSTA": "🟢", "CONSISTENTE": "🔵", "EMERGENTE": "🟡", "EN-DEBATE": "🟠", "HISTÓRICA": "🟤",
               "PSEUDOCIENCIA": "🔴", "PRÁCTICA-PROFESIONAL": "🟣", "MARCO-NORMATIVO": "⚫"}
FUERA = {"data/ESPECIFICACION.md"}
MARCA_I, MARCA_F = "<!-- cabecera:inicio -->", "<!-- cabecera:fin -->"


def cabecera(ruta, titulo):
    r = lambda d: c.rel(d, ruta)
    chip = lambda a, b, col, d: f"[![{a}](https://img.shields.io/badge/{a}-{b}-{col}?style=flat-square)]({r(d)})"
    return "\n".join([
        MARCA_I, '<div align="center">', "", f"# {titulo}", "",
        f"**{c.NOMBRE} · 60 partes · 1.200 clases**", "",
        " ".join([chip("versión", c.VERSION, "e67e22", "CHANGELOG.md"), chip("clases", "1.200", "1d4ed8", "curriculum/INDEX.md"),
                  chip("partes", "60", "7c3aed", "curriculum/INDEX.md"), chip("contenido", "CC%20BY--NC--SA%204.0", "3fb950", "LICENSE-CONTENT.md")]), "",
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
    """La parte ya pasó por la comprobación de referencias (al menos una está marcada)."""
    return any(x.get("verificada") for x in p["fuentes"])


def clase(p, cl, todas):
    ruta, n = cl["ruta"], cl["num"]
    r = lambda d: c.rel(d, ruta)
    ant = todas[n - 2] if n > 1 else None
    sig = todas[n] if n < len(todas) else None
    letra, bn, *_ = c.bloque_de(p["parte"])
    nav = " · ".join(x for x in [
        f"[← {ant['id']}]({r(ant['ruta'])})" if ant else "",
        f"[⬆ Parte {p['parte']:02d}]({r(p['dir'] + '/README.md')})", f"[📘 Bloque {letra}]({r(f'curriculum/bloques/{letra}.md')})",
        f"[{sig['id']} →]({r(sig['ruta'])})" if sig else ""] if x)
    k = [t for t, _ in cl["conceptos"]]
    ficha = f"assets/clases/{cl['id']}.svg"
    c.escribir(ficha, f.mapa_clase(p, cl))
    preg = "\n\n".join(f"**{i}. {q}**" for i, (q, _) in enumerate(cl["autoevaluacion"], 1))
    resp = "\n".join(f"{i}. {a}" for i, (_, a) in enumerate(cl["autoevaluacion"], 1))
    fuentes = lambda tipos: lista(referencia(x, revisada(p)) for x in p["fuentes"] if x["tipo"].split()[0] in tipos)
    prim = fuentes({"primaria"}) or "- Sin fuente primaria asignada a esta parte: pendiente de verificación."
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
**Parte {p['parte']:02d} · {p['nombre']}** · clase {(n - 1) % 20 + 1}/20 · {NIVEL_ICONO[cl['nivel']]} `{cl['nivel']}`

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

**Prerrequisitos:** {f"[clase {ant['id']} · {ant['titulo']}]({r(ant['ruta'])})" if ant else "ninguno: es el punto de partida del programa."}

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

**Debate de fondo de la parte:** {p['debate_central']}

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

## 📚 Fuentes de la parte

**Primarias**

{prim}

**Revisiones, manuales y guías**

{otras}

> {aviso}

## 🔗 Conexiones

- **Anterior:** {f"[{ant['id']} · {ant['titulo']}]({r(ant['ruta'])})" if ant else "—"}
- **Siguiente:** {f"[{sig['id']} · {sig['titulo']}]({r(sig['ruta'])})" if sig else "—"}
- **Parte:** [{p['nombre']}]({r(p['dir'] + '/README.md')})

## 🛡️ Límites profesionales y seguridad

Este contenido sirve para estudiar. No permite diagnosticar, tratar ni evaluar a nadie. Si tú u otra persona están en riesgo, consulta [ayuda inmediata]({r('docs/SEGURIDAD_Y_LIMITES.md')}).

{nav}
"""
    pagina(ruta, f"Clase {cl['id']} — {cl['titulo']}", cuerpo)


def parte(p, ps):
    n, ruta = p["parte"], p["dir"] + "/README.md"
    r = lambda d: c.rel(d, ruta)
    letra, bn, *_ = c.bloque_de(n)
    c.escribir(f"assets/partes/{n:02d}.svg", f.cabecera_parte(p))
    c.escribir(f"assets/partes/{n:02d}-recorrido.svg", f.recorrido(p))
    nav = " · ".join(x for x in [
        f"[← Parte {n - 1:02d}]({r(ps[n - 2]['dir'] + '/README.md')})" if n > 1 else "",
        f"[📘 Bloque {letra}]({r(f'curriculum/bloques/{letra}.md')})", f"[📋 Índice]({r('curriculum/INDEX.md')})",
        f"[Parte {n + 1:02d} →]({r(ps[n]['dir'] + '/README.md')})" if n < 60 else ""] if x)
    lab, caso = p["laboratorio"], p["caso"]
    clases = "\n".join(
        f"- **[{cl['id']} · {cl['titulo']}]({cl['id']}.md)** {NIVEL_ICONO[cl['nivel']]} — {cl['pregunta']}" for cl in p["clases"])
    glos = "\n".join(f"| **{c.celda(g['termino'])}** | {c.celda(g['tecnica'])} | {c.celda(g['simple'])} |" for g in p["glosario"])
    marcar = revisada(p)
    tabla = "| Autor | Año | Obra | Tipo |" + (" Referencia |" if marcar else "") + "\n|---|---:|---|---|" + ("---|" if marcar else "") + "\n"
    tabla += "\n".join(f"| {c.celda(x['autor'])} | {x['anio']} | *{c.celda(x['titulo'])}* | {x['tipo']} |"
                       + (f" {estado(x)} |" if marcar else "") for x in p["fuentes"])
    titulo_fuentes = "Fuentes de partida" + ("" if marcar else " (por verificar)")
    pagina(ruta, f"Parte {n:02d} · {p['nombre']}", f"""
![Parte {n:02d}]({r(f'assets/partes/{n:02d}.svg')})

**Bloque {letra} · {bn}** · 20 clases · {p['clases'][0]['id']}–{p['clases'][-1]['id']}

{nav}

## 🎯 Objetivo

{p['objetivo']}

## 📖 De qué trata

""" + "\n\n".join(p["de_que_trata"]) + f"""

![Recorrido de las clases]({r(f'assets/partes/{n:02d}-recorrido.svg')})

## 🧭 Por qué está en ese lugar

{p['por_que_aqui']}

## 🧰 Antes de empezar

{p['antes_de_empezar']}

## 🔎 Clase por clase

{clases}

## ⚖️ Debate central

{p['debate_central']}

## ⚠️ Errores frecuentes

{lista(p['errores_frecuentes'])}

## 🧪 Laboratorio: {lab['titulo']}

{lab['proposito']}

""" + "\n".join(f"{i}. {s}" for i, s in enumerate(lab["pasos"], 1)) + f"""

**Entregable:** {lab['entregable']}

## 🗂️ Caso de la parte: {caso['titulo']}

> **FICTICIO.** {caso['situacion']}

**Análisis.** {caso['analisis']}

**Contracaso.** {caso['contracaso']}

## 📚 Glosario de la parte

| Término | Definición técnica | En palabras simples |
|---|---|---|
{glos}

## 🏛️ {titulo_fuentes}

{tabla}

{nav}
""")


def bloques(ps):
    filas = []
    for letra, nombre, rango, _, desc in c.BLOQUES:
        ruta = f"curriculum/bloques/{letra}.md"
        sub = [ps[n - 1] for n in rango]
        c.escribir(f"assets/bloques/{letra}.svg", f.bloque(letra, sub))
        cuerpo = f"![Bloque {letra}]({c.rel(f'assets/bloques/{letra}.svg', ruta)})\n\n## 📖 De qué trata\n\n{desc}\n\n## 🧱 Partes del bloque\n\n"
        for p in sub:
            cuerpo += (f"### [{p['parte']:02d} · {p['nombre']}]({c.rel(p['dir'] + '/README.md', ruta)})\n\n{p['objetivo']}\n\n"
                       f"**Debate central:** {p['debate_central']}\n\n")
        cuerpo += "## ✅ Cierre del bloque\n\n" + lista(
            f"Parte {p['parte']:02d}: {p['laboratorio']['entregable']}" for p in sub)
        pagina(ruta, f"Bloque {letra} · {nombre}", cuerpo)
        filas.append(f"| [{letra}](bloques/{letra}.md) | {nombre} | {rango[0]:02d}–{rango[-1]:02d} | {len(rango) * 20} |")
    return filas


def indice(ps, filas):
    ruta = "curriculum/INDEX.md"
    cuerpo = f"![Mapa de partes](../assets/mapa-partes.svg)\n\n## Bloques\n\n| Bloque | Nombre | Partes | Clases |\n|---|---|---|---:|\n" + "\n".join(filas)
    cuerpo += "\n\n## Todas las clases\n"
    for p in ps:
        cuerpo += (f"\n<details>\n<summary><b>Parte {p['parte']:02d} · {p['nombre']}</b> ({p['clases'][0]['id']}–{p['clases'][-1]['id']})</summary>\n\n"
                   f"[Abrir guía de la parte]({c.rel(p['dir'] + '/README.md', ruta)})\n\n"
                   + "\n".join(f"- [{cl['id']} · {cl['titulo']}]({c.rel(cl['ruta'], ruta)})" for cl in p["clases"]) + "\n\n</details>\n")
    pagina(ruta, "Índice de las 1.200 clases", cuerpo)

    mapa = "![Mapa de partes](../assets/mapa-partes.svg)\n"
    for p in ps:
        mapa += (f"\n## Parte {p['parte']:02d} — {p['nombre']}\n\nClases {p['clases'][0]['id']}–{p['clases'][-1]['id']}. {p['objetivo']} "
                 f"[Guía de la parte]({c.rel(p['dir'] + '/README.md', 'curriculum/mapa_60_partes.md')})\n")
    pagina("curriculum/mapa_60_partes.md", "Mapa de 60 partes", mapa)

    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(["clase", "parte", "dominio", "titulo", "pregunta", "estado", "evidencia", "archivo"])
    for p in ps:
        for cl in p["clases"]:
            w.writerow([cl["id"], f"{p['parte']:02d}", p["nombre"], cl["titulo"], cl["pregunta"], "GUIA_DESARROLLADA", cl["nivel"], cl["ruta"]])
    c.escribir("curriculum/manifest_1200.csv", out.getvalue())


def glosario(ps):
    filas = []
    for letra, nombre, rango, *_ in c.BLOQUES:
        ruta = f"glosario/bloque-{letra}.md"
        terminos = sorted(((g, ps[n - 1]) for n in rango for g in ps[n - 1]["glosario"]), key=lambda t: c.slug(t[0]["termino"]))
        cuerpo = f"![Bloque {letra}](../assets/bloques/{letra}.svg)\n\n| Término | Definición técnica | En palabras simples | Parte |\n|---|---|---|---|\n"
        cuerpo += "\n".join(f"| **{c.celda(g['termino'])}** | {c.celda(g['tecnica'])} | {c.celda(g['simple'])} | [{p['parte']:02d}]({c.rel(p['dir'] + '/README.md', ruta)}) |" for g, p in terminos)
        pagina(ruta, f"Glosario · Bloque {letra} — {nombre}", cuerpo)
        filas.append(f"| [Bloque {letra}](bloque-{letra}.md) | {nombre} | {len(terminos)} |")
    pagina("glosario/README.md", "Glosario maestro", """
![Cómo usar el glosario](../assets/docs/glosario.svg)

Cada término trae una definición técnica, una versión accesible y la parte donde se estudia. Se organiza por bloque porque un mismo término puede cambiar de sentido según el área.

## Glosarios por bloque

| Glosario | Área | Términos |
|---|---|---:|
""" + "\n".join(filas) + """

## Cómo estudiarlo

1. Tapa la columna técnica y reconstruye el término desde la versión simple.
2. Escribe un ejemplo propio y un contraejemplo.
3. Anota con qué término vecino se confunde.
4. Repasa a los 7 y a los 30 días.
""")
    c.escribir("assets/docs/glosario.svg", f.banda("Cómo usar el glosario", ["Lee la versión simple", "Pasa a la técnica", "Crea un ejemplo", "Crea un contraejemplo", "Repasa"], "Cinco pasos de estudio."))


def colecciones(ps):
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
        for letra, nombre, rango, *_ in c.BLOQUES:
            ruta = f"{carpeta}/bloque-{letra}.md"
            cuerpo = f"![{diag}](../assets/docs/{carpeta}.svg)\n\n{intro}\n"
            for n in rango:
                p = ps[n - 1]
                cuerpo += f"\n## Parte {n:02d} · [{p['nombre']}]({c.rel(p['dir'] + '/README.md', ruta)})\n\n"
                if carpeta == "casos":
                    k = p["caso"]
                    cuerpo += f"### {k['titulo']}\n\n> **FICTICIO.** {k['situacion']}\n\n**Análisis.** {k['analisis']}\n\n**Contracaso.** {k['contracaso']}\n"
                elif carpeta == "laboratorios":
                    k = p["laboratorio"]
                    cuerpo += f"### {k['titulo']}\n\n{k['proposito']}\n\n" + "\n".join(f"{i}. {s}" for i, s in enumerate(k["pasos"], 1)) + f"\n\n**Entregable:** {k['entregable']}\n"
                else:
                    pre = p["clases"][0]["autoevaluacion"][0][0]
                    cuerpo += (f"| Momento | Actividad |\n|---|---|\n| Diagnóstica | {c.celda(pre)} |\n"
                               f"| Formativa | Autoevaluaciones de las clases {p['clases'][0]['id']}–{p['clases'][-1]['id']} |\n"
                               f"| Aplicada | [{c.celda(p['clases'][18]['titulo'])}]({c.rel(p['clases'][18]['ruta'], ruta)}) |\n"
                               f"| Integradora | [{c.celda(p['clases'][19]['titulo'])}]({c.rel(p['clases'][19]['ruta'], ruta)}) |\n"
                               f"| Entregable | {c.celda(p['laboratorio']['entregable'])} |\n")
            pagina(ruta, f"{titulo} · Bloque {letra} — {nombre}", cuerpo)
            indice_.append(f"| [Bloque {letra}](bloque-{letra}.md) | {nombre} | {len(rango)} |")
        pagina(f"{carpeta}/README.md", titulo, f"![{diag}](../assets/docs/{carpeta}.svg)\n\n{intro}\n\n## Cómo se organiza\n\nUn documento por bloque, con una sección por cada parte.\n\n| Documento | Área | Partes |\n|---|---|---:|\n" + "\n".join(indice_)
               + "\n\n## Rúbrica común\n\n| Criterio | Peso |\n|---|---:|\n| Comprensión | 25% |\n| Uso de evidencia | 25% |\n| Aplicación | 30% |\n| Límites y ética | 20% |")


def rutas(ps):
    filas = []
    for nombre, para_que, nums, producto in RUTAS:
        s = c.slug(nombre)
        sub = [ps[n - 1] for n in nums]
        ruta = f"rutas/{s}.md"
        c.escribir(f"assets/rutas/{s}.svg", f.ruta(nombre, sub))
        cuerpo = (f"![Ruta {nombre}](../assets/rutas/{s}.svg)\n\n## 🎯 Para qué sirve\n\n{para_que}\n\n"
                  f"**Carga:** {len(nums)} partes · {len(nums) * 20} clases del tronco común (no se duplican).\n\n## 🧭 Recorrido\n\n"
                  "| Paso | Parte | Qué aporta | Entregable |\n|---:|---|---|---|\n")
        cuerpo += "\n".join(f"| {i} | [{p['parte']:02d} · {p['nombre']}]({c.rel(p['dir'] + '/README.md', ruta)}) | {c.celda(p['objetivo'])} | {c.celda(p['laboratorio']['entregable'])} |" for i, p in enumerate(sub, 1))
        cuerpo += (f"\n\n## 🏁 Proyecto final de la ruta\n\n{producto}\n\n## ⚠️ Límite profesional\n\n"
                   "Completar la ruta no habilita para ejercer. Las funciones profesionales exigen título, registro cuando corresponda y supervisión.")
        pagina(ruta, f"Ruta · {nombre}", cuerpo)
        filas.append(f"| [{nombre}]({s}.md) | {len(nums)} | {len(nums) * 20} |")
    c.escribir("assets/docs/rutas.svg", f.banda("Cómo elegir una ruta", ["Tronco común: partes 01–03", "Elige tu interés", "Sigue el orden", "Entrega cada laboratorio", "Proyecto final"], "Cinco pasos."))
    pagina("rutas/README.md", "Rutas de aprendizaje", "![Cómo elegir una ruta](../assets/docs/rutas.svg)\n\nCada ruta referencia partes del tronco común, sin duplicar clases. Todas comienzan por fundamentos, método y estadística.\n\n| Ruta | Partes | Clases |\n|---|---:|---:|\n" + "\n".join(filas)
           + "\n\n## Ritmo sugerido\n\n| Dedicación | Clases por semana | Una parte |\n|---|---:|---|\n| Ligera | 3 | 7 semanas |\n| Media | 5 | 4 semanas |\n| Intensiva | 10 | 2 semanas |")


def fuentes(ps):
    ruta = "fuentes/BIBLIOGRAFIA.md"
    c.escribir("assets/docs/bibliografia.svg", f.banda("Jerarquía de fuentes", ["Fuentes primarias", "Revisiones y metaanálisis", "Guías y organismos", "Manuales académicos"], "Orden de prioridad."))
    todas = [x for p in ps for x in p["fuentes"]]
    hechas = sum(bool(x.get("verificada")) for x in todas)
    cuerpo = ("![Jerarquía](../assets/docs/bibliografia.svg)\n\nObras de partida por parte. "
              f"**{hechas} de {len(todas)}** referencias están comprobadas (✅, con DOI o URL); las demás siguen **por verificar**. "
              "Una referencia comprobada no implica que cada afirmación de las clases esté cotejada con ella.\n")
    for p in ps:
        cuerpo += f"\n## Parte {p['parte']:02d} · [{p['nombre']}]({c.rel(p['dir'] + '/README.md', ruta)})\n\n" + lista(
            f"{referencia(x, False)} — {x['tipo']} — {estado(x)}" for x in p["fuentes"]) + "\n"
    pagina(ruta, "Bibliografía de partida", cuerpo)


def programa(ps):
    ruta = "docs/PROGRAMA.md"
    cuerpo = ("![Recorrido del programa](../assets/docs/programa.svg)\n\n10 bloques, 60 partes y 1.200 clases. "
              "Cada parte tiene guía, 20 clases, laboratorio, caso, glosario y fuentes.\n")
    for letra, nombre, rango, _, desc in c.BLOQUES:
        cuerpo += f"\n## Bloque {letra} · {nombre}\n\n{desc}\n"
        for n in rango:
            p = ps[n - 1]
            cuerpo += (f"\n### [Parte {n:02d} · {p['nombre']}]({c.rel(p['dir'] + '/README.md', ruta)})\n\n"
                       f"Clases {p['clases'][0]['id']}–{p['clases'][-1]['id']}. {p['objetivo']}\n\n"
                       f"- **Por qué aquí:** {p['por_que_aqui']}\n- **Debate central:** {p['debate_central']}\n"
                       f"- **Entregable:** {p['laboratorio']['entregable']}\n")
    pagina(ruta, "Programa académico", cuerpo)


def estado_contenido(ps):
    ruta = "docs/ESTADO.md"
    todas = [x for p in ps for x in p["fuentes"]]
    hechas = sum(bool(x.get("verificada")) for x in todas)
    niveles = collections.Counter(cl["nivel"] for p in ps for cl in p["clases"])
    cuerpo = ("![Del borrador a la clase completa](../assets/docs/estado.svg)\n\nEsta página se calcula desde los datos al construir.\n\n"
              "## Resumen\n\n| Aspecto | Avance |\n|---|---|\n| Guías de clase desarrolladas | 1.200 de 1.200 |\n"
              f"| Referencias comprobadas | {hechas} de {len(todas)} |\n| Clases con afirmaciones cotejadas | 0 de 1.200 |\n"
              "| Clases con revisión experta | 0 de 1.200 |\n| Clases completas (30 puntos) | 0 de 1.200 |\n\n"
              "## Etiquetas de evidencia (provisionales)\n\n| Etiqueta | Clases |\n|---|---:|\n"
              + "\n".join(f"| {NIVEL_ICONO[k]} {k} | {niveles[k]} |" for k in NIVEL_ICONO)
              + "\n\n## Referencias por parte\n\n| Parte | Nombre | Comprobadas |\n|---:|---|---:|\n"
              + "\n".join(f"| {p['parte']:02d} | [{p['nombre']}]({c.rel(p['dir'] + '/README.md', ruta)}) | "
                          f"{sum(bool(x.get('verificada')) for x in p['fuentes'])} de {len(p['fuentes'])} |" for p in ps)
              + "\n\nUna referencia comprobada no implica que las clases estén cotejadas: ver el [estándar de clase](ESTANDAR_CLASE.md).")
    pagina(ruta, "Estado del contenido", cuerpo)


def leer_propuesta(ps):
    """data/pauta_propuesta.txt → [(bloque, [módulo])]. Cada módulo: nombre, parte o None y clases nuevas."""
    bloques_ = []
    for linea in (c.RAIZ / "data" / "pauta_propuesta.txt").read_text(encoding="utf-8").splitlines():
        if linea.startswith("## "):
            bloques_.append((linea[3:].strip(), []))
        elif "|" in linea and not linea.startswith("#"):
            clave, titulos = linea.split("|", 1)
            nuevas = [x.strip() for x in titulos.split(";") if x.strip()]
            clave = clave.strip()
            if clave.startswith("+"):
                nombre = clave[1:].strip()
                nuevas += [f"Laboratorio: {nombre}", f"Evaluación aplicada: {nombre}", f"Integración: {nombre}"]
                bloques_[-1][1].append((nombre, None, nuevas))
            else:
                parte_ = ps[int(clave) - 1]
                bloques_[-1][1].append((parte_["nombre"], parte_, nuevas))
    vistas = [m[1]["parte"] for _, ms in bloques_ for m in ms if m[1]]
    assert sorted(vistas) == list(range(1, 61)), "la pauta debe incluir cada parte actual una sola vez"
    return bloques_


def pauta(ps):
    """Pauta del curso (solo títulos) y resumen por bloque y módulo en el README."""
    prop = leer_propuesta(ps)
    hoy = lambda m: len(m[1]["clases"]) if m[1] else 0
    total = lambda m: hoy(m) + len(m[2])
    mods = [m for _, ms in prop for m in ms]
    tam = [total(m) for m in mods]
    resumen = (f"| | Hoy | Propuesta |\n|---|---:|---:|\n| Bloques | {len(c.BLOQUES)} | {len(prop)} |\n"
               f"| Módulos | {len(ps)} | {len(mods)} |\n| Clases | {c.num(sum(map(hoy, mods)))} | {c.num(sum(tam))} |\n"
               f"| Clases por módulo | 20 en todos | de {min(tam)} a {max(tam)} |")
    tabla = "| Bloque propuesto | Módulos | Clases hoy | Clases propuestas |\n|---|---:|---:|---:|\n" + "\n".join(
        f"| {i}. {n} | {len(ms)} | {c.num(sum(map(hoy, ms)))} | **{c.num(sum(map(total, ms)))}** |" for i, (n, ms) in enumerate(prop, 1))

    def modulos(i, ms, desde):
        filas = "\n".join(
            f"| {i}.{j} | " + (f"[{m[0]}]({c.rel(m[1]['dir'] + '/README.md', desde)})" if m[1] else f"{m[0]} 🆕")
            + f" | {hoy(m) or '—'} | {total(m)} |" for j, m in enumerate(ms, 1))
        return "| N.º | Módulo | Hoy | Propuesta |\n|---|---|---:|---:|\n" + filas

    contenido = {}
    for linea in (c.RAIZ / "data" / "pauta_contenidos.txt").read_text(encoding="utf-8").splitlines():
        if linea and not linea.startswith("#"):
            clave, visible, texto_ = linea.split("|")
            contenido[clave] = (visible, texto_)

    def ficha(m):
        visible, texto_ = contenido[f"{m[1]['parte']:02d}" if m[1] else m[0]]
        return (visible or m[0]) + ("" if m[1] else " 🆕"), texto_

    detalle = ""
    for i, (n, ms) in enumerate(prop, 1):
        detalle += f"\n### Bloque {i} · {n} ({sum(map(total, ms))} clases)\n\n| Módulo | Contenido | Clases |\n|---|---|---:|\n"
        detalle += "".join(f"| **{i}.{j} {ficha(m)[0]}** | {ficha(m)[1]} | {total(m)} |\n" for j, m in enumerate(ms, 1))

    ruta = "docs/PAUTA.md"
    cuerpo = ("![Pauta del curso](../assets/docs/pauta.svg)\n\nBloques, módulos y títulos de clase, **sin desarrollar**. "
              "Es una **propuesta** para afinar antes de redactar: el contenido publicado sigue organizado en 10 bloques y 60 partes. "
              "Se edita en `data/pauta_propuesta.txt`. 🆕 marca lo que todavía no existe.\n\n"
              f"{resumen}\n\n## Bloques\n\n{tabla}\n")
    for i, (n, ms) in enumerate(prop, 1):
        cuerpo += f"\n## Bloque {i} · {n}\n\n{modulos(i, ms, ruta)}\n"
        for j, (nombre, parte_, nuevas) in enumerate(ms, 1):
            actuales = [cl["titulo"] for cl in parte_["clases"]] if parte_ else []
            lineas = [f"{k}. {x}" for k, x in enumerate(actuales, 1)]
            lineas += [f"{k}. 🆕 {x}" for k, x in enumerate(nuevas, len(actuales) + 1)]
            cuerpo += (f"\n<details>\n<summary><b>Módulo {i}.{j} · {nombre}</b> — {len(lineas)} clases</summary>\n\n"
                       + "\n".join(lineas) + "\n\n</details>\n")
    pagina(ruta, "Pauta del curso", cuerpo)

    readme = c.RAIZ / "README.md"
    t = readme.read_text(encoding="utf-8")
    ini, fin = "<!-- pauta:inicio -->", "<!-- pauta:fin -->"
    antes, resto = t.split(ini)
    despues = resto.split(fin)[1]
    readme.write_text(antes + ini + "\n" + resumen + "\n" + detalle + "\n" + fin + despues, encoding="utf-8")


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
    ps = c.partes()
    todas = [cl for p in ps for cl in p["clases"]]
    c.escribir("assets/portada.svg", f.portada(ps))
    c.escribir("assets/mapa-partes.svg", f.mapa_partes(ps))
    c.escribir("assets/flujo-clase.svg", f.flujo())
    c.escribir("assets/evidencia.svg", f.escala_evidencia(collections.Counter(cl["nivel"] for cl in todas)))
    for p in ps:
        parte(p, ps)
        for cl in p["clases"]:
            clase(p, cl, todas)
    filas = bloques(ps)
    indice(ps, filas)
    glosario(ps)
    colecciones(ps)
    rutas(ps)
    fuentes(ps)
    programa(ps)
    estado_contenido(ps)
    pauta(ps)
    for nombre, (titulo, pasos) in FIGURAS.items():
        c.escribir(f"assets/docs/{nombre}.svg", f.banda(titulo, pasos, f"{titulo}: " + ", ".join(pasos)))
    print(f"{len(ps)} partes, {len(todas)} clases, {estaticos()} documentos estáticos")


if __name__ == "__main__":
    main()
