<!-- doc: Validación -->
<!-- cabecera:inicio -->
<div align="center">

# Validación

**Integral Psychology Program · 17 bloques · 116 módulos · 2.104 clases**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../CHANGELOG.md) [![clases](https://img.shields.io/badge/clases-2.104-1d4ed8?style=flat-square)](../curriculum/INDEX.md) [![módulos](https://img.shields.io/badge/módulos-116-7c3aed?style=flat-square)](../curriculum/INDEX.md) [![contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) · [📋 Clases](../curriculum/INDEX.md) · [🧭 Rutas](../rutas/README.md) · [📖 Docs](README.md) · [📚 Glosario](../glosario/README.md) · [❓ FAQ](PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

![Validación](../assets/docs/validacion.svg)

## Cómo ejecutarla

```bash
python3 scripts/validar_datos.py
```

```bash
python3 scripts/construir.py
```

```bash
python3 scripts/validar.py
```

## Qué se comprueba

| Comprobación | Script |
|---|---|
| Campos obligatorios y cantidades por archivo y por clase | `validar_datos.py` |
| Etiqueta de evidencia dentro de la lista permitida | `validar_datos.py` |
| Explicación de al menos 55 palabras | `validar_datos.py` |
| Fuente marcada como verificada con fecha y DOI o URL | `validar_datos.py` |
| Títulos únicos en todo el programa y cada archivo de clases usado una vez | `validar.py` |
| Mismas secciones en todas las clases | `validar.py` |
| Cada módulo con al menos 8 términos de glosario; archivos de `data/glosario/` sin filas incompletas ni repetidas | `validar.py` |
| Enlaces internos existentes | `validar.py` |
| SVG válidos con `title` y `desc` | `validar.py` |
| Ningún Markdown sin diagrama | `validar.py` |

## Qué no comprueba

Un `OK` **no** dice que el contenido sea correcto. No se comprueba de forma automática la veracidad de las afirmaciones, que los enlaces externos sigan activos, que un DOI corresponda a la obra, la calidad pedagógica ni la pertinencia clínica, legal o cultural. Eso requiere lectura humana: ver la [lista de comprobación](../validadores/CHECKLIST.md).

---

<sub>Material educativo. No reemplaza una carrera, habilitación profesional, supervisión ni atención clínica. [Seguridad y ayuda](SEGURIDAD_Y_LIMITES.md) · [Política de fuentes](../fuentes/POLITICA_DE_FUENTES.md)</sub>
