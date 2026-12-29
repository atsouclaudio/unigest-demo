"""Refuse toute adresse e-mail qui pourrait être réelle dans les migrations."""
import pathlib
import re
import sys

erreurs = []
for fichier in pathlib.Path("migrations").rglob("*.py"):
    texte = fichier.read_text(encoding="utf-8")
    for domaine in re.findall(r"[\w.+-]+@([\w-]+(?:\.[\w-]+)+)", texte):
        if not domaine.endswith(".test"):
            erreurs.append(f"{fichier} : domaine interdit @{domaine}")

print("\n".join(erreurs) or "OK : toutes les adresses sont fictives (.test)")
sys.exit(1 if erreurs else 0)
