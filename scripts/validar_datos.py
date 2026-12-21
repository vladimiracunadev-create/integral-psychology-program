"""Valida data/partes/*.json. Uso: python3 scripts/validar_datos.py [NN ...]"""
import json, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
NIVELES = {"ROBUSTA", "CONSISTENTE", "EMERGENTE", "EN-DEBATE", "HISTÓRICA", "PSEUDOCIENCIA",
           "PRÁCTICA-PROFESIONAL", "MARCO-NORMATIVO"}
CAMPOS = ["parte", "nombre", "objetivo", "de_que_trata", "por_que_aqui", "antes_de_empezar", "debate_central",
          "errores_frecuentes", "glosario", "laboratorio", "caso", "fuentes", "clases"]
CAMPOS_CLASE = ["titulo", "pregunta", "explicacion", "contexto", "conceptos", "evidencia_favor", "limites",
                "caso", "practica", "mito", "correccion", "autoevaluacion", "nivel"]


def validar(n):
    ruta = RAIZ / "data" / "partes" / f"{n:02d}.json"
    if not ruta.exists():
        return [f"{ruta.name}: falta"]
    try:
        d = json.loads(ruta.read_text(encoding="utf-8"))
    except ValueError as e:
        return [f"{ruta.name}: JSON inválido: {e}"]
    err = [f"falta {k}" for k in CAMPOS if not d.get(k)]
    if err:
        return [f"{ruta.name}: {e}" for e in err]
    for k, lo, hi in [("de_que_trata", 3, 3), ("errores_frecuentes", 5, 5), ("glosario", 10, 10), ("fuentes", 4, 6), ("clases", 20, 20)]:
        if not lo <= len(d[k]) <= hi:
            err.append(f"{k}: {len(d[k])} (esperado {lo}-{hi})")
    for i, c in enumerate(d["clases"], 1):
        err += [f"clase {i}: falta {k}" for k in CAMPOS_CLASE if not c.get(k)]
        if len(c.get("conceptos", [])) != 4:
            err.append(f"clase {i}: conceptos != 4")
        if len(c.get("autoevaluacion", [])) != 3:
            err.append(f"clase {i}: autoevaluacion != 3")
        if c.get("nivel") not in NIVELES:
            err.append(f"clase {i}: nivel {c.get('nivel')}")
        if len(c.get("explicacion", "").split()) < 55:
            err.append(f"clase {i}: explicación corta")
    return [f"{ruta.name}: {e}" for e in err]


if __name__ == "__main__":
    nums = [int(a) for a in sys.argv[1:]] or range(1, 61)
    errores = [e for n in nums for e in validar(n)]
    print("\n".join(errores) or "OK")
    sys.exit(bool(errores))
