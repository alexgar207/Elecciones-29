# Test de afinidad programática · Elecciones generales 2026

Cuestionario ciego que compara tus opiniones con los programas electorales oficiales de 8 partidos para las elecciones generales del 29 de noviembre de 2026. Durante el test no aparece ningún nombre de partido: solo se revelan en los resultados.

**[Abrir el test](index.html)** (funciona abriendo `index.html` en el navegador, sin instalar nada).

## Qué es

- **82 afirmaciones** sobre medidas concretas, repartidas en 11 temas: Vivienda; Pensiones y Mayores; Empleo y Salarios; Autónomos y Pymes; Grandes Empresas e Impuestos; Sanidad y Educación; Modelo Territorial y Energía; Inmigración; Seguridad y Defensa; Regeneración Democrática; Digitalización e IA.
- Cada afirmación está sacada de al menos un programa y redactada de forma neutra, sin partidos, siglas ni líderes.
- Cada afirmación tiene una **explicación** sencilla (botón «i») y un **ejemplo** concreto (botón «e»), que dicen qué es la medida, no si es buena o mala.
- Partidos incluidos: PP, PSOE, VOX, Frente Amplio, ERC, Junts, PNV y EH Bildu.

## Cómo se puntúa

Cada posición de cada partido está documentada con la página del PDF de su programa:

| Valor | Significado |
|---|---|
| +1 | El programa propone la medida |
| −1 | El programa la rechaza explícitamente |
| 0 | Postura parcial o ambigua, sin mención, o solo aparece en el balance de legislatura |

Los balances de legislatura (lo que un partido dice haber hecho) no se usan como posición programática.

Puedes ordenar hasta 5 temas prioritarios, que pesan ×3, ×2,5, ×2, ×1,5 y ×1,25; el resto, ×1. Los resultados muestran tres cifras por partido:

- **Puntuación** (ordena el ranking): parte de lo que has respondido en la que el partido dice lo mismo que tú. Si un partido no se pronuncia, no suma ni resta.
- **Coincidencia**: tu acuerdo con el partido contando solo los temas en los que se pronuncia.
- **Cobertura**: parte de lo que has respondido sobre la que el partido se pronuncia.

Dentro de cada tema, el peso se reparte entre las preguntas respondidas (como mínimo entre 2), para que ningún tema cuente más por tener más preguntas. Con menos de 10 respuestas, el resultado se marca como provisional.

Al final, un desglose muestra la posición de cada partido en cada afirmación, con la cita y un enlace al PDF en la página correspondiente.

## Archivos

| Archivo | Contenido |
|---|---|
| `index.html` | La aplicación web (un solo archivo, con los datos incrustados) |
| `preguntas.json` | Afirmaciones, explicaciones, ejemplos y posiciones con fuentes |
| `build.py` | Genera `preguntas.json` (posiciones y fuentes) |
| `textos.py` | Explicaciones y ejemplos de cada afirmación |
| `actualizar_index.py` | Incrusta `preguntas.json` dentro de `index.html` |
| `calcular_afinidad.py` | Calcula el resultado desde la línea de comandos |
| `pesos.json` | Pesos por tema y descripción del método |
| `progrmas electorales/` | PDF de los programas analizados |

Para modificar los datos:

```
python build.py
python actualizar_index.py
```

## Limitaciones

- Mide coincidencia con **programas**, no con lo que cada partido puede aplicar, sus pactos posibles ni su historial de cumplimiento.
- No tiene en cuenta el voto útil ni el reparto de escaños en tu circunscripción.
- Solo incluye los 8 programas analizados.
- Las posiciones se localizaron con lectura de los apartados de cada tema y búsquedas por palabras clave; puede haber menciones que no se hayan detectado. Todas las fuentes están citadas para poder auditarlas.
- Las páginas citadas son las del visor de PDF, no el número impreso.

Es una herramienta informativa y no una recomendación de voto.
