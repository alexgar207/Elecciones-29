"""Calcula la afinidad con cada partido a partir de preguntas.json, pesos.json y un archivo de respuestas.

Uso:  python calcular_afinidad.py respuestas.json
respuestas.json: {"1": 1, "2": -1, "3": 0, ...}  (id de la afirmación -> 1 / 0 / -1)

- Peso por afirmación: peso de la categoría / max(respondidas en la categoría, MIN_RESP_CATEGORIA).
  Una categoría con una sola respuesta aporta como máximo la mitad de su peso.
- Coincidencia: coincidencias ponderadas / peso de las afirmaciones en que el partido se pronuncia.
- Cobertura: peso de las afirmaciones en que el partido se pronuncia / peso total respondido.
- Puntuación global (ordena la tabla): coincidencias ponderadas / peso total respondido
  = coincidencia x cobertura.
"""
import json
import sys
from collections import Counter
from pathlib import Path

MIN_RESP_CATEGORIA = 2   # una categoría con menos respuestas no recibe su peso completo
MIN_RESP_TOTAL = 10      # por debajo, el resultado se marca como provisional

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


def fallo(msg):
    sys.exit("Error: " + msg)


base = Path(__file__).parent
preguntas = json.loads((base / "preguntas.json").read_text(encoding="utf-8"))
pesos = json.loads((base / "pesos.json").read_text(encoding="utf-8"))["pesos"]
if len(sys.argv) != 2:
    fallo("uso: python calcular_afinidad.py respuestas.json")
respuestas_raw = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))

# --- Validaciones ---
partidos = sorted({p for q in preguntas for p in q["posiciones"]})
incompletas = [q["id"] for q in preguntas if set(q["posiciones"]) != set(partidos)]
if incompletas:
    fallo(f"estas afirmaciones no tienen posición para todos los partidos: {incompletas}")
sin_peso = sorted({q["categoria"] for q in preguntas} - set(pesos))
if sin_peso:
    fallo(f"estas categorías no tienen peso en pesos.json: {sin_peso}")
ids = {q["id"] for q in preguntas}
respuestas = {}
for k, v in respuestas_raw.items():
    if not str(k).isdigit() or int(k) not in ids:
        fallo(f"la respuesta '{k}' no corresponde a ninguna afirmación")
    if v not in (-1, 0, 1) or isinstance(v, bool):
        fallo(f"la respuesta a la afirmación {k} debe ser -1, 0 o 1 (es {v!r})")
    respuestas[int(k)] = v

# --- Cálculo ---
respondidas = [q for q in preguntas if respuestas.get(q["id"], 0) != 0 and pesos[q["categoria"]] > 0]
n_resp_cat = Counter(q["categoria"] for q in respondidas)
coincide = dict.fromkeys(partidos, 0.0)
opina = dict.fromkeys(partidos, 0.0)
total = 0.0
for q in respondidas:
    r = respuestas[q["id"]]
    w = pesos[q["categoria"]] / max(n_resp_cat[q["categoria"]], MIN_RESP_CATEGORIA)
    total += w
    for partido, pos in q["posiciones"].items():
        if pos["valor"] != 0:
            opina[partido] += w
            if pos["valor"] == r:
                coincide[partido] += w

if total == 0:
    fallo("no hay respuestas con 1 o -1 en categorías con peso mayor que 0.")

# --- Avisos ---
avisos = []
if len(respondidas) < MIN_RESP_TOTAL:
    avisos.append(f"RESULTADO PROVISIONAL: solo {len(respondidas)} respuestas con opinión (mínimo recomendado: {MIN_RESP_TOTAL}).")
pocas = sorted(c for c, n in n_resp_cat.items() if n < MIN_RESP_CATEGORIA)
if pocas:
    avisos.append(f"Con una sola respuesta, estas categorías cuentan solo la mitad de su peso: {', '.join(pocas)}.")

# --- Salida ---
filas = []
for partido in partidos:
    coinc = 100 * coincide[partido] / opina[partido] if opina[partido] else None
    filas.append((partido, 100 * coincide[partido] / total, coinc, 100 * opina[partido] / total))
filas.sort(key=lambda x: -x[1])

for a in avisos:
    print("AVISO:", a)
if avisos:
    print()
print(f"{'Partido':15s} {'Puntuación':>11s} {'Coincidencia':>13s} {'Cobertura':>10s}")
for partido, punt, coinc, cob in filas:
    c = "    sin datos" if coinc is None else f"{coinc:11.1f} %"
    print(f"{partido:15s} {punt:9.1f} % {c} {cob:9.1f} %")
print("""
Puntuación global (ordena la tabla): parte de lo que has respondido (ponderado) en la que el partido
  dice lo mismo que tú. Es igual a coincidencia x cobertura.
Coincidencia: % de acuerdo contando solo las afirmaciones en las que el partido se pronuncia.
Cobertura: parte de lo que has respondido sobre la que el partido se pronuncia.

Cómo leerla: la puntuación trata igual el silencio y el desacuerdo. Un partido con 100 % de coincidencia
y 60 % de cobertura empata con otro con 60 % de coincidencia y 100 % de cobertura, pero no es lo mismo:
el primero no discrepa nunca de ti, aunque calla en muchos temas; el segundo habla de todo y discrepa
en el 40 %. Mira las dos columnas antes de sacar conclusiones.""")
