"""Incrusta el contenido de preguntas.json dentro de index.html.

Uso:  python actualizar_index.py
Ejecútalo cada vez que cambies preguntas.json.
"""
import json
import re
from pathlib import Path

base = Path(__file__).parent
datos = json.loads((base / "preguntas.json").read_text(encoding="utf-8"))
incrustado = json.dumps(datos, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")

html_path = base / "index.html"
html = html_path.read_text(encoding="utf-8")
patron = re.compile(r'(<script id="datos" type="application/json">)(.*?)(</script>)', re.S)
if not patron.search(html):
    raise SystemExit('Error: no encuentro <script id="datos" type="application/json"> en index.html')
html = patron.sub(lambda m: m.group(1) + incrustado + m.group(3), html, count=1)
html_path.write_text(html, encoding="utf-8")
print(f"index.html actualizado con {len(datos)} afirmaciones.")
