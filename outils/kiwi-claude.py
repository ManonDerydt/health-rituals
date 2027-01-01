"""Prépare la page Kiwi pour Claude : même code, sans les fichiers que seule la version web utilise.
Usage : python3 outils/kiwi-claude.py <fichier de sortie>"""
import pathlib, re, sys
s = (pathlib.Path(__file__).parent.parent / 'kiwi/index.html').read_text()
s, n = re.subn(r'<script>if \(location\.pathname.*?</script>\n|<link rel="(?:manifest|apple-touch-icon|icon)"[^>]*>\n', '', s)
assert n == 4, n
pathlib.Path(sys.argv[1]).write_text(s.replace('<!doctype html>', '<!DOCTYPE html>', 1))
