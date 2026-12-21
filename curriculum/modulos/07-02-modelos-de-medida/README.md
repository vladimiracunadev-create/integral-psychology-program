<!-- cabecera:inicio -->
<div align="center">

# Módulo 7.2 · Modelos de medida

**Integral Psychology Program · 17 bloques · 116 módulos · 2.104 clases**

[![versión](https://img.shields.io/badge/versión-0.2.0-e67e22?style=flat-square)](../../../CHANGELOG.md) [![clases](https://img.shields.io/badge/clases-2.104-1d4ed8?style=flat-square)](../../INDEX.md) [![módulos](https://img.shields.io/badge/módulos-116-7c3aed?style=flat-square)](../../INDEX.md) [![contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../../../LICENSE-CONTENT.md)

[🏠 Inicio](../../../README.md) · [📋 Clases](../../INDEX.md) · [🧭 Rutas](../../../rutas/README.md) · [📖 Docs](../../../docs/README.md) · [📚 Glosario](../../../glosario/README.md) · [❓ FAQ](../../../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

![Módulo 7.2](../../../assets/modulos/7.2.svg)

**Bloque 7 · Medición y evaluación** · 23 clases

[← Módulo 7.1](../07-01-fundamentos-de-psicometria/README.md) · [📘 Bloque 7](../../bloques/07-medicion-y-evaluacion.md) · [📋 Índice](../../INDEX.md) · [Módulo 7.3 →](../07-03-entrevista-y-observacion/README.md)

## 📌 Contenido

Análisis factorial, Rasch y TRI, tests adaptativos, sesgo, invarianza, adaptación cultural.

## 🎯 Objetivo

Aplicar e interpretar críticamente modelos factoriales y de respuesta al ítem, estudiar la invarianza y el sesgo, y planificar adaptaciones de instrumentos entre lenguas y culturas.

## 📖 De qué trata

Este módulo profundiza en los modelos que describen cómo las respuestas observadas dependen de atributos latentes. Comienza con el análisis factorial exploratorio: preparar la matriz, decidir cuántos factores retener, rotar e interpretar sin atribuir existencia automática a cada dimensión. Continúa con el análisis confirmatorio, donde una teoría se traduce en restricciones contrastables, y con estructuras bifactoriales y jerárquicas que plantean cómo puntuar y qué significa un factor general.

El segundo bloque presenta la teoría de respuesta al ítem. Explica curvas características, parámetros de dificultad, discriminación y adivinación, modelos para respuestas graduadas y la información que cada reactivo aporta en distintos niveles del atributo. Estas ideas permiten estimar precisión variable, construir pruebas a medida, equiparar formas y administrar tests adaptativos. También se examinan los supuestos de dimensionalidad e independencia local y las consecuencias de ignorarlos.

La última sección trata de la justicia en la medición. Se distinguen diferencias reales, funcionamiento diferencial, sesgo y predicción desigual; se estudia la invarianza entre grupos y los procedimientos de traducción y adaptación cultural. Se revisan enfoques alternativos como los análisis de redes y los modelos diagnósticos, y se cierra con un dictamen integrado sobre un instrumento ficticio, atendiendo a consecuencias para personas reales, transparencia y límites de cada técnica.

## 🧭 Por qué está en ese lugar

Continúa Psicometría I y requiere correlación, regresión, álgebra básica y nociones de estimación. Prepara la evaluación cognitiva y de personalidad, la investigación avanzada con ecuaciones estructurales y el uso responsable de medidas en contextos interculturales. También entrega criterios para revisar artículos que publican instrumentos.

## 🧰 Antes de empezar

Repasa confiabilidad, validez, regresión logística y correlación parcial. Es útil instalar un entorno gratuito como R o JASP, aunque los conceptos pueden seguirse con las salidas simuladas. Todos los datos y reactivos de los ejemplos son inventados. No se exige experiencia previa programando.

## 🔎 Clase por clase

![Recorrido de las clases](../../../assets/modulos/7.2-recorrido.svg)

- **[07.02.01 · Modelos de variables latentes](01.md)** 🔵 — ¿Cómo se explica un conjunto de correlaciones mediante atributos no observados?
- **[07.02.02 · Preparar la matriz antes de factorizar](02.md)** 🟢 — ¿Cuándo tienen los datos condiciones para un análisis factorial?
- **[07.02.03 · Extracción y número de factores](03.md)** 🟢 — ¿Cuántas dimensiones conviene retener?
- **[07.02.04 · Rotar e interpretar una solución factorial](04.md)** 🟢 — ¿Cómo leer las cargas sin inventar significados?
- **[07.02.05 · Especificar un modelo confirmatorio](05.md)** 🟢 — ¿Cómo convertir una teoría de la estructura en un modelo contrastable?
- **[07.02.06 · Juzgar el ajuste sin ritualizar umbrales](06.md)** 🟠 — ¿Qué significa que un modelo ajuste bien?
- **[07.02.07 · Factor general, subescalas y modelos jerárquicos](07.md)** 🟠 — ¿Cuándo tiene sentido informar una puntuación total y subpuntuaciones?
- **[07.02.08 · Curvas características y modelo de Rasch](08.md)** 🟢 — ¿Cómo depende la probabilidad de acertar del nivel de la persona?
- **[07.02.09 · Discriminación y adivinación: modelos de dos y tres parámetros](09.md)** 🟢 — ¿Qué añade permitir que los ítems difieran en pendiente y azar?
- **[07.02.10 · Respuestas graduadas y categorías politómicas](10.md)** 🟢 — ¿Cómo modelar ítems con varias categorías ordenadas?
- **[07.02.11 · Información del ítem y precisión variable](11.md)** 🟢 — ¿Dónde del continuo mide mejor una prueba?
- **[07.02.12 · Supuestos de dimensionalidad e independencia local](12.md)** 🔵 — ¿Qué ocurre cuando las respuestas dependen de algo más que theta?
- **[07.02.13 · Equiparación y tests adaptativos](13.md)** 🟢 — ¿Cómo comparar personas que respondieron preguntas diferentes?
- **[07.02.14 · Funcionamiento diferencial de los ítems](14.md)** 🟢 — ¿Puede una pregunta favorecer a un grupo entre personas de igual nivel?
- **[07.02.15 · Invarianza de medida entre grupos y tiempos](15.md)** 🟢 — ¿Cuándo pueden compararse legítimamente puntuaciones de grupos?
- **[07.02.16 · Traducir y adaptar entre lenguas y culturas](16.md)** ⚫ — ¿Cómo conservar el significado sin copiar palabra por palabra?
- **[07.02.17 · Redes, clases latentes y modelos diagnósticos](17.md)** 🟡 — ¿Qué alternativas existen al factor continuo?
- 07.02.18 · Análisis bifactorial — *por redactar*
- 07.02.19 · Modelos de teoría de respuesta multidimensional — *por redactar*
- 07.02.20 · Construir un banco de ítems — *por redactar*
- **[07.02.21 · Taller de modelado reproducible](21.md)** 🟣 — ¿Cómo documentar un análisis latente para que otros puedan evaluarlo?
- **[07.02.22 · Peritaje de equidad de una prueba de admisión](22.md)** 🟣 — ¿Cómo dictaminar si una prueba trata con justicia a distintos grupos?
- **[07.02.23 · Elegir el modelo según la pregunta y sus consecuencias](23.md)** 🔵 — ¿Cómo integrar factores, respuesta al ítem y equidad en una estrategia?

## ⚖️ Debate central

¿Los factores latentes representan causas reales de las respuestas o son resúmenes convenientes de correlaciones? El modelo reflectivo supone que el atributo produce los indicadores; los enfoques de redes proponen que los elementos se influyen entre sí, y los formativos que componen el índice. Distintos modelos pueden ajustar datos parecidos, de modo que la elección exige teoría, diseños longitudinales o experimentales y no solo índices estadísticos.

## ⚠️ Errores frecuentes

- Retener factores solo porque sus autovalores superan uno.
- Aceptar un modelo como verdadero porque sus índices de ajuste son aceptables.
- Modificar un modelo con índices de modificación y presentarlo como confirmatorio.
- Concluir que una diferencia de medias entre grupos demuestra que el test está sesgado.
- Dar por equivalente una versión traducida sin evidencia sobre su funcionamiento.

## 🧪 Laboratorio: Análisis factorial y de ítems de una base simulada

Comparar lo que informan un modelo factorial y un modelo de respuesta graduada sobre la misma escala ficticia.

1. Simular o descargar de materiales del curso una base inventada con dos dimensiones y dos grupos.
2. Preregistrar hipótesis sobre estructura y reactivos problemáticos.
3. Ejecutar un análisis exploratorio en una mitad con análisis paralelo y rotación oblicua.
4. Ajustar el modelo confirmatorio en la otra mitad e informar varios índices y residuos.
5. Estimar un modelo de respuesta graduada por dimensión y graficar la información.
6. Contrastar invarianza entre los dos grupos paso a paso.
7. Redactar conclusiones separando lo confirmado de lo exploratorio.

**Entregable:** Informe reproducible con código o registro de pasos, tablas, gráficos de información y una recomendación argumentada sobre la puntuación a usar.

## 🗂️ Caso del módulo: La escala que cruzó el océano

> **FICTICIO.** Un equipo imaginario traduce con un programa automático una escala de bienestar escolar creada en otro país. Comparan las medias de dos regiones y anuncian que los alumnos del norte tienen menor bienestar. Un reactivo usa una expresión idiomática que muchos interpretan como cansancio físico y otro menciona actividades inexistentes en escuelas rurales. El informe muestra un ajuste aceptable en la muestra total, pero no analiza grupos, no documenta consultas con estudiantes ni conserva la versión retrotraducida. El equipo planea publicar un ranking.

**Análisis.** La comparación carece de base: no se ha establecido que la escala mida lo mismo en ambas regiones. Un buen ajuste global puede ocultar estructuras o interceptos distintos. Los dos reactivos descritos son candidatos a funcionamiento diferencial por lengua y experiencia. Se requiere un proceso de adaptación con traductores y especialistas, entrevistas cognitivas, piloto en cada región, análisis de invarianza y de ítems, y abstenerse de publicar rankings mientras no exista comparabilidad suficiente. También conviene informar estos límites a las escuelas.

**Contracaso.** Si el equipo hubiera adaptado los reactivos con estudiantes de ambas regiones, demostrado invarianza de cargas e interceptos y replicado el resultado en una muestra nueva, la diferencia de medias sería interpretable, aunque sus causas seguirían requiriendo investigación. Aun así habría que revisar los dos reactivos señalados antes de decidir sobre apoyos.

## 📚 Glosario del módulo

| Término | Definición técnica | En palabras simples |
|---|---|---|
| **Carga factorial** | Coeficiente que relaciona un indicador con un factor latente en el modelo. | Cuánto se vincula cada pregunta con la dimensión. |
| **Comunalidad** | Proporción de varianza de un indicador explicada por los factores comunes. | La parte de una pregunta que comparte con las demás. |
| **Rotación** | Transformación de la solución factorial que facilita su interpretación sin cambiar el ajuste. | Girar los ejes para leer mejor los resultados. |
| **Theta** | Parámetro que representa la posición de la persona en el continuo latente. | El nivel estimado de la habilidad o rasgo. |
| **Curva característica del ítem** | Función que relaciona el nivel latente con la probabilidad de cada respuesta. | El dibujo de cómo cambia la probabilidad de acertar según el nivel. |
| **Función de información** | Precisión que aporta un ítem o test en cada valor del continuo latente. | En qué niveles la prueba mide mejor. |
| **Independencia local** | Ausencia de dependencia entre respuestas una vez condicionado el atributo latente. | Que una pregunta no se conteste por lo dicho en otra. |
| **Funcionamiento diferencial** | Diferencia en la probabilidad de respuesta entre grupos con igual nivel latente. | Una pregunta que resulta distinta para personas con la misma capacidad. |
| **Invarianza de medida** | Igualdad de la relación entre indicadores y factores a través de grupos u ocasiones. | Que la prueba mida del mismo modo en todos. |
| **Equiparación** | Procedimiento estadístico que sitúa formas distintas en una escala intercambiable. | Hacer comparables dos versiones de un examen. |

## 🏛️ Fuentes de partida (por verificar)

| Autor | Año | Obra | Tipo |
|---|---:|---|---|
| Thurstone, L. L. | 1947 | *Multiple Factor Analysis* | primaria |
| Rasch, G. | 1960 | *Probabilistic Models for Some Intelligence and Attainment Tests* | primaria |
| Samejima, F. | 1969 | *Estimation of latent ability using a response pattern of graded scores* | primaria |
| Embretson, S. E. y Reise, S. P. | 2000 | *Item Response Theory for Psychologists* | manual |
| Brown, T. A. | 2015 | *Confirmatory Factor Analysis for Applied Research* | manual |
| International Test Commission | 2017 | *Guidelines for Translating and Adapting Tests* | guía |

[← Módulo 7.1](../07-01-fundamentos-de-psicometria/README.md) · [📘 Bloque 7](../../bloques/07-medicion-y-evaluacion.md) · [📋 Índice](../../INDEX.md) · [Módulo 7.3 →](../07-03-entrevista-y-observacion/README.md)

---

<sub>Material educativo. No reemplaza una carrera, habilitación profesional, supervisión ni atención clínica. [Seguridad y ayuda](../../../docs/SEGURIDAD_Y_LIMITES.md) · [Política de fuentes](../../../fuentes/POLITICA_DE_FUENTES.md)</sub>
