<!-- doc: Checklist de validación -->
<!-- cabecera:inicio -->
<div align="center">

# Checklist de validación

**Integral Psychology Program · 60 partes · 1.200 clases**

[![versión](https://img.shields.io/badge/versión-0.2.0-e67e22?style=flat-square)](../CHANGELOG.md) [![clases](https://img.shields.io/badge/clases-1.200-1d4ed8?style=flat-square)](../curriculum/INDEX.md) [![partes](https://img.shields.io/badge/partes-60-7c3aed?style=flat-square)](../curriculum/INDEX.md) [![contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) · [📋 Clases](../curriculum/INDEX.md) · [🧭 Rutas](../rutas/README.md) · [📖 Docs](../docs/README.md) · [📚 Glosario](../glosario/README.md) · [❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

![Checklist de validación](../assets/docs/checklist.svg)

## Comprobaciones automáticas

| Comprobación | Herramienta |
|---|---|
| 60 archivos de datos con 20 clases, 10 términos y 4–6 fuentes | `scripts/validar_datos.py` |
| 1.200 IDs y títulos únicos | `scripts/validar.py` |
| Todos los enlaces internos existen | `scripts/validar.py` |
| Todos los SVG son XML válido, con `title` y `desc` | `scripts/validar.py` |
| Todas las clases tienen las mismas secciones | `scripts/validar.py` |
| Ningún `.md` publicado sin diagrama | `scripts/validar.py` |

```bash
python3 scripts/validar.py
```

## Revisión humana (pendiente hasta que se haga)

- [ ] Progresión y prerrequisitos coherentes dentro de cada parte
- [ ] Sin duplicación innecesaria entre partes
- [ ] Etiquetas de evidencia revisadas por especialista
- [ ] Referencias verificadas (autor, año, edición, DOI)
- [ ] Ciencia, historia, controversia y pseudociencia bien separadas
- [ ] Casos respetuosos y claramente ficticios
- [ ] Límites profesionales revisados en clínica, forense y crisis
- [ ] Auditoría final de vacíos

## Cómo reportar un fallo

Abre un issue con el número de clase, la frase exacta, por qué es incorrecta y la fuente que lo demuestra.

---

<sub>Material educativo. No reemplaza una carrera, habilitación profesional, supervisión ni atención clínica. [Seguridad y ayuda](../docs/SEGURIDAD_Y_LIMITES.md) · [Política de fuentes](../fuentes/POLITICA_DE_FUENTES.md)</sub>
