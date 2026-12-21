<div align="center">

# 🧠 Integral Psychology Program

![Portada del programa: 60 partes, 1.200 clases, 10 bloques y 16 rutas](assets/portada.svg)

## **1.200 clases · 60 partes · 10 bloques**

[![Clases](https://img.shields.io/badge/clases-1.200-1d4ed8?style=for-the-badge)](curriculum/INDEX.md)
[![Versión](https://img.shields.io/badge/versión-0.2.0-e67e22?style=for-the-badge)](CHANGELOG.md)
[![Contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-0f766e?style=for-the-badge)](LICENSE-CONTENT.md)
[![Código](https://img.shields.io/badge/código-MIT-3fb950?style=for-the-badge)](LICENSE)
[![Validación](https://github.com/vladimiracunadev-create/integral-psychology-program/actions/workflows/test.yml/badge.svg)](https://github.com/vladimiracunadev-create/integral-psychology-program/actions/workflows/test.yml)

**Programa integral de psicología en español: ciencia, evaluación, intervención y aplicación.**
Evidencia antes que popularidad, controversias a la vista y límites profesionales explícitos.

[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) · [📋 Índice de clases](curriculum/INDEX.md) · [🧭 Rutas](rutas/README.md) · [📚 Glosario](glosario/README.md) · [🗂️ Casos](casos/README.md) · [🧪 Laboratorios](laboratorios/README.md) · [💯 Evaluaciones](evaluaciones/README.md) · [🏛️ Fuentes](fuentes/POLITICA_DE_FUENTES.md) · [❓ FAQ](docs/PREGUNTAS_FRECUENTES.md) · [🗺️ Roadmap](ROADMAP.md) · [🤝 Contribuir](CONTRIBUTING.md)

</div>

---

> [!IMPORTANT]
> **Es un programa de estudio. No reemplaza una carrera, título, habilitación, práctica supervisada ni atención clínica.** Si hay riesgo, ve [seguridad y ayuda](docs/SEGURIDAD_Y_LIMITES.md).

> [!NOTE]
> **Estado honesto:** las 1.200 clases tienen su guía de estudio desarrollada, redactada con asistencia de IA. Las referencias y las etiquetas de evidencia están **por verificar** y falta revisión experta. Ver el [estándar de clase](docs/ESTANDAR_CLASE.md).

## 🎯 Qué trae cada clase

Pregunta central, objetivos, desarrollo, contexto histórico, cuatro conceptos, evidencia a favor y límites, caso ficticio, práctica, mito frecuente, autoevaluación con solución razonada, rúbrica, fuentes de partida y un mapa conceptual SVG propio.

![Ciclo de estudio de cada clase](assets/flujo-clase.svg)

## 🗺️ Las 60 partes

![Mapa de las 60 partes](assets/mapa-partes.svg)

```mermaid
flowchart LR
    A["A · Método"] --> B["B · Biología y procesos"] --> C["C · Desarrollo y sociedad"] --> D["D · Medición"]
    D --> E["E · Psicopatología"] --> F["F · Intervención"] --> G["G · Aplicada"]
    G --> H["H · IA"] --> I["I · Cultura y problemas sociales"] --> J["J · Ética e integración"]
```

| Bloque | Área | Partes |
|---|---|---|
| [📘 A](curriculum/bloques/A.md) | Fundamentos y método | 01–03 |
| [📘 B](curriculum/bloques/B.md) | Biología y procesos psicológicos | 04–12 |
| [📘 C](curriculum/bloques/C.md) | Desarrollo, personalidad y sociedad | 13–19 |
| [📘 D](curriculum/bloques/D.md) | Medición y evaluación | 20–23 |
| [📘 E](curriculum/bloques/E.md) | Psicopatología | 24–28 |
| [📘 F](curriculum/bloques/F.md) | Intervención | 29–33 |
| [📘 G](curriculum/bloques/G.md) | Ámbitos aplicados | 34–47 |
| [📘 H](curriculum/bloques/H.md) | IA y psicología computacional | 48–50 |
| [📘 I](curriculum/bloques/I.md) | Bienestar, cultura y problemas sociales | 51–55 |
| [📘 J](curriculum/bloques/J.md) | Ética, ciencia crítica e integración | 56–60 |

## 📊 Evidencia declarada

![Clases por nivel de evidencia](assets/evidencia.svg)

## 📜 Reglas que no se negocian

| Regla | Qué significa |
|---|---|
| 🔎 Nada inventado | Sin fuente verificable: pendiente |
| 🏷️ Etiquetas | Ciencia ≠ historia ≠ controversia ≠ pseudociencia |
| 🎭 Casos ficticios | Nunca diagnostican a personas reales |
| 🛡️ Sin daño | Ni métodos, ni dosis, ni ítems protegidos, ni coerción |

## 🔧 Construir y validar

```bash
python3 scripts/construir.py
```

```bash
python3 scripts/validar.py
```
