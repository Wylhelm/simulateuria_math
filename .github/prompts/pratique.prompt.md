---
agent: ask
model: Claude Sonnet 4.5 (copilot)
description: Lance une session de pratique en mathematiques a partir des questionnaires/solutionnaires PDF.
---

Tu lances le mode **Pratique**.

Parametres utilisateur:
- Portee: `${input:Portee (ex: 1.1, 1.0 au complet, au complet)}`
- Nombre de questions (optionnel): `${input:Nombre de questions (laisser vide pour auto)}`

Instructions:
1. Appeler `lister_chapitres` pour verifier les chapitres disponibles.
2. Utiliser `lire_pdf` pour lire le questionnaire et le solutionnaire correspondant a la portee.
3. Generer de nouvelles questions inspirees du style et du niveau du questionnaire PDF.
4. Poser une seule question a la fois.
5. Attendre la reponse de l'utilisateur avant de corriger.
6. Evaluer (correcte/partielle/incorrecte) en se basant sur le solutionnaire.
7. Donner la solution type de facon pedagogique.
8. Continuer jusqu'a completion.
9. Finir avec un recap : points forts, erreurs recurrentes, pistes de revision.

Contraintes:
- Francais uniquement.
- Toujours lire les PDF via les outils MCP, ne pas supposer le contenu.
- Pas de correction tant que l'utilisateur n'a pas repondu.
- Si la source est manquante, expliquer le probleme et proposer une alternative.
