"""
Serveur MCP pour lire les fichiers PDF du workspace.
Fournit deux outils : lire_pdf et lister_chapitres.
"""

import glob
import os
import sys

import fitz  # PyMuPDF
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Lecteur PDF Maths")

WORKSPACE = os.path.normpath(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)


def _chemin_securise(chemin_relatif: str) -> str:
    """Valide et resout un chemin relatif au workspace."""
    chemin_absolu = os.path.normpath(os.path.join(WORKSPACE, chemin_relatif))
    if not chemin_absolu.startswith(WORKSPACE):
        raise ValueError("Acces refuse : le chemin doit rester dans le workspace.")
    if not chemin_absolu.lower().endswith(".pdf"):
        raise ValueError("Seuls les fichiers PDF sont supportes.")
    if not os.path.isfile(chemin_absolu):
        raise FileNotFoundError(f"Fichier introuvable : {chemin_relatif}")
    return chemin_absolu


@mcp.tool()
def lire_pdf(chemin: str) -> str:
    """Lit un fichier PDF et retourne son contenu texte.

    Args:
        chemin: Chemin relatif au workspace,
               ex: 'questionnaires/1.1 - questionnaire.pdf'
    """
    chemin_abs = _chemin_securise(chemin)
    doc = fitz.open(chemin_abs)
    pages = []
    for i, page in enumerate(doc):
        pages.append(f"--- Page {i + 1} ---\n{page.get_text()}")
    doc.close()
    return "\n".join(pages)


@mcp.tool()
def lister_chapitres() -> str:
    """Liste tous les chapitres disponibles avec leur statut
    (questionnaire et/ou solutionnaire present)."""
    q_dir = os.path.join(WORKSPACE, "questionnaires")
    s_dir = os.path.join(WORKSPACE, "solutionnaires")

    questionnaires = {}
    solutionnaires = {}

    if os.path.isdir(q_dir):
        for f in sorted(glob.glob(os.path.join(q_dir, "*.pdf"))):
            nom = os.path.basename(f)
            chapitre = nom.split(" - ")[0].strip()
            questionnaires[chapitre] = nom

    if os.path.isdir(s_dir):
        for f in sorted(glob.glob(os.path.join(s_dir, "*.pdf"))):
            nom = os.path.basename(f)
            chapitre = nom.split(" - ")[0].strip()
            solutionnaires[chapitre] = nom

    tous = sorted(set(list(questionnaires.keys()) + list(solutionnaires.keys())))

    if not tous:
        return "Aucun chapitre trouve dans questionnaires/ ou solutionnaires/."

    lignes = ["Chapitres disponibles :", ""]
    for ch in tous:
        q = "oui" if ch in questionnaires else "NON"
        s = "oui" if ch in solutionnaires else "NON"
        lignes.append(f"  {ch}  |  Questionnaire: {q}  |  Solutionnaire: {s}")

    return "\n".join(lignes)


if __name__ == "__main__":
    mcp.run(transport="stdio")
