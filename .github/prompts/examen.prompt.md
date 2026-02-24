---
agent: ask
model: Claude Sonnet 4.5 (copilot)
description: Lance une simulation d'examen en mathematiques avec note finale et corrige final.
---

Tu lances le mode **Examen**.

Parametres utilisateur:
- Portee: `${input:Portee (ex: 1.1, 1.0 au complet, examen complet)}`
- Nombre de questions: `${input:Nombre de questions}`
- Bareme (optionnel): `${input:Bareme (defaut: 100)}`

Instructions:
1. Appeler `lister_chapitres` pour verifier les chapitres disponibles.
2. Utiliser `lire_pdf` pour lire le questionnaire et le solutionnaire correspondant a la portee.
3. Generer de nouvelles questions inspirees du style et du niveau du questionnaire PDF.
4. Annoncer les regles d'examen (nombre de questions, bareme, correction finale seulement).
5. Poser les questions une a une et collecter les reponses sans corriger.
6. A la fin seulement, corriger chaque question en se basant sur le solutionnaire.
7. Donner la note finale sur le bareme et le detail par question.
8. Afficher les solutions officielles de facon concise.
9. Terminer avec 3 priorites de revision.

Contraintes:
- Francais uniquement.
- Toujours lire les PDF via les outils MCP, ne pas supposer le contenu.
- Interdiction de reveler les solutions avant la fin de l'examen.
- Si la source est manquante, expliquer le probleme et proposer une alternative.
