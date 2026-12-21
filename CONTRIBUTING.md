<!-- doc: Guía de contribución -->
<!-- cabecera:inicio -->
<div align="center">

# Guía de contribución

**Integral Psychology Program · 17 bloques · 116 módulos · 2.104 clases**

[![versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=flat-square)](CHANGELOG.md) [![clases](https://img.shields.io/badge/clases-2.104-1d4ed8?style=flat-square)](curriculum/INDEX.md) [![módulos](https://img.shields.io/badge/módulos-116-7c3aed?style=flat-square)](curriculum/INDEX.md) [![contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) · [📋 Clases](curriculum/INDEX.md) · [🧭 Rutas](rutas/README.md) · [📖 Docs](docs/README.md) · [📚 Glosario](glosario/README.md) · [❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

![Guía de contribución](assets/docs/contribuir.svg)

## Qué se necesita más

1. Comprobar las referencias de los módulos pendientes (ver [estado](docs/ESTADO.md)).
2. Redactar los módulos en preparación.
3. Cotejar afirmaciones de las clases con el texto de sus fuentes.
4. Revisión especializada por área.
5. Estudios clásicos e investigación contemporánea con cita.
6. Ejemplos con contexto latinoamericano.

## Flujo

1. Abre un issue describiendo el cambio.
2. Edita `data/partes/NN.json` (clases), `data/glosario/` (glosarios) o un documento a mano (no el Markdown generado; ver [arquitectura](docs/ARQUITECTURA.md)).
3. Construye y valida:

```bash
python3 scripts/construir.py
```

```bash
python3 scripts/validar.py
```

4. Envía un pull request con la fuente que respalda el cambio.

## Cómo marcar una fuente comprobada

```json
{"autor": "…", "anio": 1990, "titulo": "…", "tipo": "primaria",
 "verificada": "AAAA-MM-DD", "doi": "10.…", "url": "https://…"}
```

Pon `doi` o `url` solo si los consultaste tú y coinciden con la obra. Ver la [política de fuentes](fuentes/POLITICA_DE_FUENTES.md).

## Estilo

Español neutro, frases claras, sin cifras sin respaldo y con casos declarados como ficticios.

## No se aceptan

Referencias sin comprobar presentadas como verificadas, casos reales identificables, ítems de tests protegidos ni contenido que facilite daño.

Al participar aceptas el [código de conducta](CODE_OF_CONDUCT.md) y publicas tu aporte bajo las [licencias](LICENSE-CONTENT.md) del proyecto.

---

<sub>Material educativo. No reemplaza una carrera, habilitación profesional, supervisión ni atención clínica. [Seguridad y ayuda](docs/SEGURIDAD_Y_LIMITES.md) · [Política de fuentes](fuentes/POLITICA_DE_FUENTES.md)</sub>
