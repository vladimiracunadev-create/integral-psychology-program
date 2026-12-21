<!-- doc: Política de fuentes -->
<!-- cabecera:inicio -->
<div align="center">

# Política de fuentes

**Integral Psychology Program · 60 partes · 1.200 clases**

[![versión](https://img.shields.io/badge/versión-0.2.0-e67e22?style=flat-square)](../CHANGELOG.md) [![clases](https://img.shields.io/badge/clases-1.200-1d4ed8?style=flat-square)](../curriculum/INDEX.md) [![partes](https://img.shields.io/badge/partes-60-7c3aed?style=flat-square)](../curriculum/INDEX.md) [![contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) · [📋 Clases](../curriculum/INDEX.md) · [🧭 Rutas](../rutas/README.md) · [📖 Docs](../docs/README.md) · [📚 Glosario](../glosario/README.md) · [❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

![Política de fuentes](../assets/docs/fuentes.svg)

## Prioridad

1. Fuentes primarias (el estudio, la obra o la norma original).
2. Revisiones sistemáticas y metaanálisis.
3. Guías profesionales y organismos oficiales.
4. Manuales académicos.

## Qué se registra de cada fuente

| Campo | Ejemplo de lo que responde |
|---|---|
| Autor y año | ¿Quién lo dijo y cuándo? |
| DOI o URL | ¿Dónde se comprueba? |
| Población | ¿Sobre quiénes? |
| Diseño | ¿Permite inferir causa? |
| Limitaciones | ¿Qué no se puede concluir? |
| Nivel de evidencia | ¿Cuánto pesa? |

## Reglas

- **No se inventan referencias.** Sin fuente verificable se escribe `PENDIENTE DE VERIFICAR`.
- La relevancia histórica no equivale a vigencia: un estudio clásico puede no haberse replicado.
- Una IA no es fuente. Puede fabricar citas verosímiles.
- No se reproducen ítems de tests protegidos ni textos con derechos.

## Cómo se marca una referencia

En `data/partes/NN.json`, cada entrada de `fuentes` comprobada lleva:

| Campo | Contenido |
|---|---|
| `verificada` | Fecha de la comprobación (`AAAA-MM-DD`) |
| `doi` | DOI devuelto por Crossref o por la editorial en esa comprobación |
| `url` | Página consultada (editorial, repositorio, catálogo u organismo) |

`verificada` exige al menos `doi` o `url`; el validador lo comprueba. Se compara autor, año, título y tipo con el registro consultado. **No significa que se haya leído la obra completa.** Sin esa marca, la referencia se muestra como pendiente.

## Estado actual

- **Partes 26–33:** referencias comprobadas; el texto de las partes 28 y 29 quedó a medio revisar y las partes 24 y 25 están pendientes. Lo corregido y lo que quedó pendiente está en el [informe de verificación](VERIFICACION_E_F.md).
- **Resto de partes:** la [bibliografía de partida](BIBLIOGRAFIA.md) lista obras conocidas, **sin verificar**.
- En ninguna parte está el texto de las clases cotejado frase por frase, y las etiquetas de evidencia siguen sin revisión.

---

<sub>Material educativo. No reemplaza una carrera, habilitación profesional, supervisión ni atención clínica. [Seguridad y ayuda](../docs/SEGURIDAD_Y_LIMITES.md) · [Política de fuentes](POLITICA_DE_FUENTES.md)</sub>
