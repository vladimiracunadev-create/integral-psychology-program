<!-- doc: Arquitectura -->
<!-- cabecera:inicio -->
<div align="center">

# Arquitectura

**Integral Psychology Program · 17 bloques · 116 módulos · 2.104 clases**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](../CHANGELOG.md) [![clases](https://img.shields.io/badge/clases-2.104-1d4ed8?style=flat-square)](../curriculum/INDEX.md) [![módulos](https://img.shields.io/badge/módulos-116-7c3aed?style=flat-square)](../curriculum/INDEX.md) [![contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) · [📋 Clases](../curriculum/INDEX.md) · [🧭 Rutas](../rutas/README.md) · [📖 Docs](README.md) · [📚 Glosario](../glosario/README.md) · [❓ FAQ](PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

![Arquitectura](../assets/docs/arquitectura.svg)

El programa se define en `data/programa.txt`, las clases redactadas viven en `data/partes/`, los glosarios complementarios en `data/glosario/` y todo lo demás se genera. Sin dependencias externas: basta Python 3.

```mermaid
flowchart LR
    P[data/programa.txt] --> C
    D[data/partes/NN.json] --> V1[validar_datos.py]
    G[data/glosario] --> C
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
| `data/programa.txt` | Bloques, módulos, orden y títulos por redactar | No |
| `data/partes/` | Clases redactadas, un archivo por módulo | No |
| `data/glosario/` | Glosarios temáticos y términos de los módulos en preparación | No |
| `scripts/` | Construcción y validación | No |
| `curriculum/` | Índice, bloques, módulos, clases y manifiesto CSV | Sí |
| `glosario/`, `casos/`, `laboratorios/`, `evaluaciones/`, `rutas/` | Vistas derivadas | Sí |
| `assets/` | Figuras SVG | Sí |
| `fuentes/VERIFICACION_E_F.md` | Informe de comprobación | No |
| `fuentes/BIBLIOGRAFIA.md` | Referencias por módulo | Sí |
| `docs/PROGRAMA.md`, `docs/ESTADO.md` | Programa académico y estado real | Sí |
| `README.md` (sección Programa) | Bloques y módulos | Sí |
| Resto de `docs/`, `clases/`, `validadores/`, raíz | Documentos a mano | Solo cabecera y pie |

## Scripts

| Archivo | Función |
|---|---|
| `comun.py` | Nombre, versión, lectura del programa y los datos, utilidades |
| `construir.py` | Genera páginas y figuras; pone cabecera y pie a los documentos marcados |
| `glosarios.py` | Arma el diccionario y los glosarios, y comprueba su cobertura |
| `figuras.py` | Dibuja los SVG |
| `docs_figuras.py` | Define el diagrama de cada documento |
| `rutas_def.py` | Define las 16 rutas |
| `validar_datos.py` | Estructura y cantidades de cada archivo de clases, y marcas de verificación |
| `validar.py` | IDs, títulos, enlaces, SVG, secciones y diagramas |

## Convenciones

- Un documento a mano empieza con la línea `<!-- doc: Título -->`; el generador inserta la cabecera y el pie.
- Todo Markdown publicado enlaza al menos un diagrama SVG con `title` y `desc`.
- El código de una clase es `bloque.módulo.posición`. El número `NN` de `data/partes/` identifica el archivo, no el orden.
- La versión se define en `scripts/comun.py`.

## Integración continua

El flujo `.github/workflows/test.yml` valida los datos, reconstruye, exige que no haya diferencias con lo publicado (`git diff --exit-code`) y valida el resultado.

---

<sub>Material educativo. No reemplaza una carrera, habilitación profesional, supervisión ni atención clínica. [Seguridad y ayuda](SEGURIDAD_Y_LIMITES.md) · [Política de fuentes](../fuentes/POLITICA_DE_FUENTES.md)</sub>
