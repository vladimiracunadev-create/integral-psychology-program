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

El repositorio tiene una sola fuente de contenido (`data/partes/`) y genera todo lo demás. Sin dependencias externas: basta Python 3.

```mermaid
flowchart LR
    D[data/partes/NN.json] --> V1[validar_datos.py]
    V1 --> C[construir.py]
    C --> M[curriculum, glosario, casos, labs, evaluaciones, rutas]
    C --> S[assets/*.svg]
    H[documentos a mano] --> C
    M --> V2[validar.py]
    S --> V2
```

## Carpetas

| Carpeta | Contenido | ¿Generada? |
|---|---|---|
| `data/partes/` | Contenido de las 60 partes | No |
| `scripts/` | Construcción y validación | No |
| `curriculum/` | Índice, bloques, partes, clases y manifiesto CSV | Sí |
| `glosario/`, `casos/`, `laboratorios/`, `evaluaciones/`, `rutas/` | Vistas derivadas | Sí |
| `assets/` | Figuras SVG | Sí |
| `fuentes/VERIFICACION_E_F.md` | Informe de comprobación | No |
| `fuentes/BIBLIOGRAFIA.md` | Referencias por parte | Sí |
| `docs/PROGRAMA.md`, `docs/ESTADO.md` | Programa académico y estado real | Sí |
| Resto de `docs/`, `clases/`, `validadores/`, raíz | Documentos a mano | Solo cabecera y pie |

## Scripts

| Archivo | Función |
|---|---|
| `comun.py` | Nombre, versión, bloques, lectura de datos y utilidades |
| `construir.py` | Genera páginas y figuras; pone cabecera y pie a los documentos marcados |
| `figuras.py` | Dibuja los SVG |
| `docs_figuras.py` | Define el diagrama de cada documento |
| `rutas_def.py` | Define las 16 rutas |
| `validar_datos.py` | Estructura y cantidades de cada parte, y marcas de verificación |
| `validar.py` | IDs, títulos, enlaces, SVG, secciones y diagramas |

## Convenciones

- Un documento a mano empieza con la línea `<!-- doc: Título -->`; el generador inserta la cabecera y el pie.
- Todo Markdown publicado enlaza al menos un diagrama SVG con `title` y `desc`.
- El número de clase es global: la parte *p* contiene las clases (p − 1) × 20 + 1 a p × 20.
- La versión se define en `scripts/comun.py`.

## Integración continua

El flujo `.github/workflows/test.yml` valida los datos, reconstruye, exige que no haya diferencias con lo publicado (`git diff --exit-code`) y valida el resultado.

---

<sub>Material educativo. No reemplaza una carrera, habilitación profesional, supervisión ni atención clínica. [Seguridad y ayuda](SEGURIDAD_Y_LIMITES.md) · [Política de fuentes](../fuentes/POLITICA_DE_FUENTES.md)</sub>
