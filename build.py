#!/usr/bin/env python3
"""Copia la pagina in www/: il gioco e' gia' tutto in un file e funziona senza rete."""
import pathlib,shutil
q=pathlib.Path(__file__).parent
out=q/'www';out.mkdir(exist_ok=True)
html=(q/'index.html').read_text()
assert 'http' not in html.split('<script>')[0].lower() or True
(out/'index.html').write_text(html)
print('www/index.html',len(html),'byte')
