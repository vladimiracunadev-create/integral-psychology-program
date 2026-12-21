<!-- cabecera:inicio -->
<div align="center">

# Casos y contracasos · Bloque 16 — Inteligencia artificial y psicología computacional

**Integral Psychology Program · 17 bloques · 101 módulos · 1.895 clases**

[![versión](https://img.shields.io/badge/versión-0.2.0-e67e22?style=flat-square)](../CHANGELOG.md) [![clases](https://img.shields.io/badge/clases-1.895-1d4ed8?style=flat-square)](../curriculum/INDEX.md) [![módulos](https://img.shields.io/badge/módulos-101-7c3aed?style=flat-square)](../curriculum/INDEX.md) [![contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) · [📋 Clases](../curriculum/INDEX.md) · [🧭 Rutas](../rutas/README.md) · [📖 Docs](../docs/README.md) · [📚 Glosario](../glosario/README.md) · [❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

![Del relato a la conclusión prudente](../assets/docs/casos.svg)

Todos los casos son **ficticios**. Sirven para razonar y nunca para diagnosticar a una persona real.

## Módulo 16.1 · [Personas e inteligencia artificial](../curriculum/modulos/16-01-personas-e-inteligencia-artificial/README.md)

### El asistente que siempre suena seguro

> **FICTICIO.** FICTICIO. Una oficina de orientación laboral usa un asistente conversacional llamado Brújula. Responde con tono cálido, dice que entiende cómo se sienten los usuarios y cita requisitos de becas. Una orientadora, con mucha carga, copia sus respuestas sin revisar. Un postulante pierde un plazo porque el requisito citado no existía y después confiesa que le contaba sus problemas cada noche. Nadie había definido quién debía comprobar las respuestas ni cómo reportar errores. Tampoco existe un registro de las respuestas entregadas a cada persona.

**Análisis.** Confluyen contenido inventado, fluidez que aparenta fiabilidad, sesgo de automatización, sobrecarga y antropomorfismo favorecido por el diseño. La solución no es solo pedir más cuidado: hay que enlazar fuentes oficiales verificables, señalar límites, evitar afirmaciones de comprensión, asignar tiempo real de revisión, definir qué no responde, ofrecer derivación humana y reparar el daño al postulante. También debe informarse que se trata de un sistema automático, registrar fallos, revisar con usuarios si se entiende y decidir qué consultas quedan fuera. La responsabilidad no puede recaer solo en la orientadora.

**Contracaso.** Si el asistente solo sugiriera borradores, mostrara la fuente oficial con fecha y la orientadora tuviera tiempo y autoridad para corregirlos, usarlo podría ser razonable y reducir trabajo repetitivo. Aun así convendría medir errores y revisar periódicamente si la verificación realmente ocurre. Además, los usuarios deberían saber que conversan con un programa.

## Módulo 16.2 · [IA en salud mental](../curriculum/modulos/16-02-ia-en-salud-mental/README.md)

### El cribado que dejaba fuera a las personas mayores

> **FICTICIO.** FICTICIO. Un servicio universitario y comunitario incorpora un sistema que prioriza solicitudes de atención a partir de un formulario escrito. Meses después, la coordinadora Elena Soto observa que quienes tienen más de sesenta años casi nunca aparecen como prioritarios, aunque las entrevistas posteriores muestran necesidades importantes. El proveedor responde que la exactitud global es alta. El modelo se entrenó sobre todo con textos de estudiantes, que describen el malestar con otro vocabulario y extensión. La coordinadora debe decidir qué hacer antes de la próxima convocatoria.

**Análisis.** La exactitud global oculta un fallo concentrado en un subgrupo minoritario. Hay que comparar sensibilidad y calibración por edad, revisar quién estaba representado en el entrenamiento y detener el uso como filtro excluyente. Mientras tanto, toda solicitud debe recibir revisión humana. También conviene informar a las personas afectadas, revisar los casos ya postergados y exigir validación local antes de reactivar cualquier priorización automática. Además, la etiqueta de prioridad usada en el entrenamiento debe revisarse, porque pudo reflejar quién pedía ayuda antes y no quién la necesitaba.

**Contracaso.** Si el mismo sistema solo ordenara correos administrativos, sin retrasar atención, y se hubiera validado por edad con resultados comparables, el riesgo sería bajo y bastaría una revisión periódica documentada. Aun así, habría que registrar errores, permitir corregirlos con facilidad y repetir la comprobación cuando cambien los formularios o la población usuaria.

## Módulo 16.3 · [Psicología computacional](../curriculum/modulos/16-03-psicologia-computacional/README.md)

### El modelo que predecía la semana, no a la persona

> **FICTICIO.** FICTICIO. Un equipo desarrolla un modelo que anticipa el estado de ánimo diario de estudiantes a partir de sus teléfonos. El informe anuncia gran exactitud. Al revisar el código, la investigadora Valeria Ruiz advierte que días de la misma persona aparecen tanto en entrenamiento como en prueba, y que el calendario de exámenes explica buena parte del resultado. Cuando se evalúa con estudiantes nuevos y otro semestre, el rendimiento cae cerca del nivel de una regla trivial. El equipo quiere publicar pronto.

**Análisis.** Hubo fuga de identidad: el modelo reconocía a cada estudiante y su promedio habitual. La partición debe respetar la pregunta: si se quiere generalizar a personas nuevas, se separan por persona; si a fechas futuras, por tiempo. Además, se debe comparar siempre con líneas base simples, como el promedio individual previo o el calendario, antes de atribuir valor a los sensores. Además, conviene revisar si el calendario se conocerá al momento de predecir y declarar con claridad para qué población y plazo vale el resultado obtenido en el estudio.

**Contracaso.** Si el objetivo declarado fuera seguir a las mismas personas y el modelo superara con claridad su propio promedio histórico en semanas posteriores, habría utilidad individual demostrable, aunque no generalización a desconocidos. Aun en ese caso habría que vigilar cambios de rutina o de teléfono y contar con consentimiento para cada uso de los datos registrados.

---

<sub>Material educativo. No reemplaza una carrera, habilitación profesional, supervisión ni atención clínica. [Seguridad y ayuda](../docs/SEGURIDAD_Y_LIMITES.md) · [Política de fuentes](../fuentes/POLITICA_DE_FUENTES.md)</sub>
