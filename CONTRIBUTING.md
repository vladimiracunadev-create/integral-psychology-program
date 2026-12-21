<!-- doc: Guía de contribución -->
<!-- cabecera:inicio -->
<div align="center">

# Guía de contribución

**Integral Psychology Program · 60 partes · 1.200 clases**

[![versión](https://img.shields.io/badge/versión-0.2.0-e67e22?style=flat-square)](CHANGELOG.md) [![clases](https://img.shields.io/badge/clases-1.200-1d4ed8?style=flat-square)](curriculum/INDEX.md) [![partes](https://img.shields.io/badge/partes-60-7c3aed?style=flat-square)](curriculum/INDEX.md) [![contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) · [📋 Clases](curriculum/INDEX.md) · [🧭 Rutas](rutas/README.md) · [📖 Docs](docs/README.md) · [📚 Glosario](glosario/README.md) · [❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

![Guía de contribución](assets/docs/contribuir.svg)

## Qué se necesita más

1. Verificar referencias (edición, DOI).
2. Revisión especializada por área.
3. Estudios clásicos e investigación contemporánea con cita.
4. Ejemplos con contexto latinoamericano.

## Flujo

1. Abre un issue describiendo el cambio.
2. Edita `data/partes/NN.json` (no el Markdown generado).
3. Ejecuta:

```bash
python3 scripts/construir.py
```

```bash
python3 scripts/validar.py
```

4. Envía un pull request con la fuente que respalda el cambio.

## No se aceptan

Referencias sin verificar presentadas como verificadas, casos reales identificables, ítems de tests protegidos ni contenido que facilite daño.

---

<sub>Material educativo. No reemplaza una carrera, habilitación profesional, supervisión ni atención clínica. [Seguridad y ayuda](docs/SEGURIDAD_Y_LIMITES.md) · [Política de fuentes](fuentes/POLITICA_DE_FUENTES.md)</sub>
