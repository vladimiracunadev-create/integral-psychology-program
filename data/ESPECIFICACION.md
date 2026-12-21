# Especificación de datos

## Programa (`data/programa.txt`)

Una línea `## Bloque | descripción` por bloque y una por módulo: `NN | nombre | contenido | clases por redactar` para los módulos redactados y `+ | nombre | contenido | clases por redactar` para los que están en preparación. Los títulos se separan con `;`. El orden de las líneas es el orden de estudio.

## Glosarios (`data/glosario/`)

Archivos de texto con columnas separadas por `|`. `modulos.txt` lleva una línea `@nombre del módulo` y debajo `término | en palabras simples | definición técnica`, para los módulos en preparación. Los demás (`clinico`, `metodo`, `autores`, `siglas`, `bilingue`, `confusiones`) indican sus columnas en la primera línea. Los términos de los módulos redactados y los conceptos de las clases salen de `data/partes/`.

## Clases redactadas (`data/partes/NN.json`)

Un archivo por módulo redactado. `NN` identifica el archivo. JSON UTF-8 válido, en español neutro.

```json
{
 "parte": 1,
 "nombre": "igual que en el mapa",
 "objetivo": "1-2 frases",
 "de_que_trata": ["3 párrafos de 60-90 palabras cada uno"],
 "por_que_aqui": "prerrequisitos y qué prepara (40-80 palabras)",
 "antes_de_empezar": "40-80 palabras",
 "debate_central": "la controversia científica principal del módulo (60-100 palabras)",
 "errores_frecuentes": ["5 frases"],
 "glosario": [{"termino": "", "tecnica": "definición técnica", "simple": "definición accesible"}],
 "laboratorio": {"titulo": "", "proposito": "", "pasos": ["5-7 pasos"], "entregable": ""},
 "caso": {"titulo": "", "situacion": "FICTICIO, 80-120 palabras", "analisis": "80-120 palabras", "contracaso": "50-80 palabras"},
 "fuentes": [{"autor": "", "anio": 1890, "titulo": "", "tipo": "primaria | revisión | metaanálisis | manual | guía"}],
 "clases": [
  {
   "titulo": "título específico y único, sin la palabra 'clase' ni numeración",
   "pregunta": "pregunta central",
   "explicacion": "qué se estudia, 70-100 palabras, concreto: teorías, autores, mecanismos",
   "contexto": "origen histórico, 25-45 palabras",
   "conceptos": [["término", "definición breve"]],
   "evidencia_favor": "25-50 palabras",
   "limites": "evidencia contraria, límites o controversia, 25-50 palabras",
   "caso": "caso FICTICIO aplicado, 30-55 palabras",
   "practica": "ejercicio concreto con un producto verificable, 25-45 palabras",
   "mito": "simplificación frecuente, 1 frase",
   "correccion": "por qué es incorrecta, 1-2 frases",
   "autoevaluacion": [["pregunta", "respuesta razonada en 1-2 frases"]],
   "nivel": "ROBUSTA | CONSISTENTE | EMERGENTE | EN-DEBATE | HISTÓRICA | PSEUDOCIENCIA | PRÁCTICA-PROFESIONAL | MARCO-NORMATIVO"
  }
 ]
}
```

Cantidades exactas: 20 clases, 10 términos de glosario, 4-6 fuentes por archivo; 4 conceptos y 3 pares de autoevaluación por clase.
Las 20 clases progresan de lo básico a lo avanzado; las tres últimas son: laboratorio aplicado, evaluación aplicada con caso, e integración y síntesis (con título específico de la parte).

## Marca de verificación (opcional en cada fuente)

```json
{"autor": "", "anio": 1990, "titulo": "", "tipo": "primaria",
 "verificada": "AAAA-MM-DD", "doi": "10.…", "url": "https://…"}
```

`verificada` exige `doi` o `url`, y `doi`/`url` exigen `verificada`. Significado en la [política de fuentes](../fuentes/POLITICA_DE_FUENTES.md).

![Del dato a la afirmación](../assets/docs/fuentes.svg)

## Reglas de rigor
- No inventar referencias, cifras ni estudios. En `fuentes` solo obras clásicas o muy conocidas de cuya existencia, autoría y año haya certeza. Sin DOI ni URL al redactar; se añaden al comprobarlas.
- No dar tamaños de efecto ni porcentajes si no hay certeza.
- Señalar fallos de replicación conocidos cuando corresponda.
- Seguridad: sin detalles de métodos de autolesión o suicidio; sin dosis de fármacos; sin reproducir ítems protegidos de tests; ningún contenido sirve para autodiagnóstico ni para manipular o coaccionar a personas.
- Casos siempre ficticios y con trato respetuoso.
