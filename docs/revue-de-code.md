# Grille de revue de code (TP7)

Règle de bienveillance : on commente le code, jamais la personne. On propose plutôt qu'on impose.

Projet individuel : la revue humaine est une auto-revue, faite à froid, grille en main,
puis l'IA joue le 3e relecteur.

| Critère | Questions à se poser | OK / À revoir | Commentaire |
|---|---|---|---|
| Lisibilité | Noms explicites ? Fonctions courtes ? PEP 8 respecté ? | | |
| Correction | Cas limites traités ? Erreurs gérées par des exceptions métier ? Besoin de la user story couvert ? | | |
| Conception | Une responsabilité par classe ? Couches respectées (pas de règle métier dans l'API) ? Pas de duplication ? | | |
| Sécurité | Entrées validées ? Aucun secret dans le code ? | | |
| Tests | Un test par scénario Gherkin ? Tests lisibles (AAA) ? CI et Quality Gate vertes ? | | |

## Relecture par l'IA (3e relecteur)

- Ce que l'IA a signalé et que j'avais vu : …
- Ce que l'IA a signalé et que je n'avais pas vu : …
- Ce que j'ai vu et que l'IA a manqué : …
- Remarques de l'IA rejetées, et pourquoi : …
