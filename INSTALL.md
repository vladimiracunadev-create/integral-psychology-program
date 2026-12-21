<!-- doc: Instalación y uso local -->
<!-- cabecera:inicio -->
<div align="center">

# Instalación y uso local

**Integral Psychology Program · 17 bloques · 116 módulos · 2.104 clases**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](CHANGELOG.md) [![clases](https://img.shields.io/badge/clases-2.104-1d4ed8?style=flat-square)](curriculum/INDEX.md) [![módulos](https://img.shields.io/badge/módulos-116-7c3aed?style=flat-square)](curriculum/INDEX.md) [![contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) · [📋 Clases](curriculum/INDEX.md) · [🧭 Rutas](rutas/README.md) · [📖 Docs](docs/README.md) · [📚 Glosario](glosario/README.md) · [❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

![Instalación](assets/docs/instalar.svg)

Para **leer** no hay que instalar nada: navega el repositorio en GitHub desde el [índice](curriculum/INDEX.md).

## Requisitos para construir

- Git
- Python 3 (sin paquetes adicionales)

## Descargar

```bash
git clone https://github.com/vladimiracunadev-create/integral-psychology-program.git
```

```bash
cd integral-psychology-program
```

## Construir y validar

```bash
python3 scripts/construir.py
```

```bash
python3 scripts/validar.py
```

En Windows, usa `py` en lugar de `python3` si ese es el nombre instalado.

## Leer sin conexión

Abre la carpeta con un editor que muestre Markdown. Los SVG se ven en cualquier navegador.

## Problemas comunes

| Síntoma | Causa probable | Solución |
|---|---|---|
| `validar.py` indica secciones distintas o enlaces rotos | Falta reconstruir | Ejecuta `construir.py` primero |
| CI falla en `git diff --exit-code` | No se confirmaron los archivos generados | Construye y confirma el resultado |
| Error de JSON | Coma o comillas en `data/partes/` | Ejecuta `validar_datos.py NN` |

---

<sub>Material educativo. No reemplaza una carrera, habilitación profesional, supervisión ni atención clínica. [Seguridad y ayuda](docs/SEGURIDAD_Y_LIMITES.md) · [Política de fuentes](fuentes/POLITICA_DE_FUENTES.md)</sub>
