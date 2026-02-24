# Guide rapide - Agent Copilot Maths

## Ce qui est configure
- Instructions globales : `.github/copilot-instructions.md`
- Prompt pratique : `.github/prompts/pratique.prompt.md`
- Prompt examen : `.github/prompts/examen.prompt.md`
- Serveur MCP (lecture PDF) : `tools/pdf_reader_mcp.py`
- Configuration MCP : `.vscode/mcp.json`

## Installation (une seule fois)
```powershell
pip install -r tools/requirements.txt
```
Cela installe les dependances du serveur MCP : `mcp` et `PyMuPDF`.

Ensuite, dans VS Code, le serveur MCP demarrera automatiquement grace a `.vscode/mcp.json`.

## Structure attendue des sources
- `questionnaires/<chapitre> - questionnaire.pdf`
- `solutionnaires/<chapitre> - solutionnaire.pdf`

Exemple:
- `questionnaires/1.1 - questionnaire.pdf`
- `solutionnaires/1.1 - solutionnaire.pdf`

## Commandes naturelles dans le chat
Tu peux taper directement:
- `pratiquons 1.1`
- `pratiquons 1.0 au complet`
- `pratiquons au complet`
- `examen sur 1.1`
- `examen sur 1.0 au complet`
- `examen complet`

## Prompts slash (optionnel)
Tu peux aussi utiliser:
- `/pratique`
- `/examen`

Ils te demanderont la portee et d'autres parametres.

## Logique des modes
- Pratique: question -> ta reponse -> correction immediate -> question suivante.
- Examen: toutes les reponses d'abord -> correction finale -> note -> solutions.

## Conseils pratiques
- Garde des noms de fichiers coherents par chapitre pour l'association questionnaire/solutionnaire.
- Si un chapitre n'a pas de solutionnaire, ajoute-le avant de lancer l'examen.
- L'agent genere des questions supplementaires basees sur le style des PDF (il ne se limite pas aux questions du PDF).
- Le serveur MCP valide que les chemins restent dans le workspace (securite).
