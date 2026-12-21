<!-- doc: Arquitectura -->
<!-- cabecera:inicio -->
<div align="center">

# Arquitectura

**Integral Psychology Program · 60 partes · 1.200 clases**

[![versión](https://img.shields.io/badge/versión-0.2.0-e67e22?style=flat-square)](../CHANGELOG.md) [![clases](https://img.shields.io/badge/clases-1.200-1d4ed8?style=flat-square)](../curriculum/INDEX.md) [![partes](https://img.shields.io/badge/partes-60-7c3aed?style=flat-square)](../curriculum/INDEX.md) [![contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) · [📋 Clases](../curriculum/INDEX.md) · [🧭 Rutas](../rutas/README.md) · [📖 Docs](README.md) · [📚 Glosario](../glosario/README.md) · [❓ FAQ](PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

![Arquitectura](../assets/docs/arquitectura.svg)

```mermaid
flowchart LR
    D[data/partes/NN.json] --> V1[validar_datos.py]
    V1 --> C[construir.py]
    C --> M[curriculum, glosario, casos, labs, rutas]
    C --> S[assets/*.svg]
    M --> V2[validar.py]
    S --> V2
```

| Carpeta | Contenido | ¿Generada? |
|---|---|---|
| `data/partes/` | Fuente del contenido | No |
| `scripts/` | Construcción y validación | No |
| `curriculum/` | Índice, bloques, partes y clases | Sí |
| `glosario/`, `casos/`, `laboratorios/`, `evaluaciones/`, `rutas/` | Vistas derivadas | Sí |
| `assets/` | Figuras SVG | Sí |
| `docs/`, `clases/`, `validadores/` | Documentos a mano (cabecera automática) | No |

Sin dependencias externas: basta Python 3.

```bash
python3 scripts/construir.py
```

---

<sub>Material educativo. No reemplaza una carrera, habilitación profesional, supervisión ni atención clínica. [Seguridad y ayuda](SEGURIDAD_Y_LIMITES.md) · [Política de fuentes](../fuentes/POLITICA_DE_FUENTES.md)</sub>
