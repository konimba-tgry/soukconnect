# Grille de revue de code (TP7)

Règle de bienveillance : on commente le code, jamais la personne. On propose plutôt qu'on impose.

Projet individuel : la revue humaine est une auto-revue, faite à froid, grille en main,
puis l'IA joue le 3e relecteur.

| Critère | Questions à se poser | OK / À revoir | Commentaire |
|---|---|---|---|
| Lisibilité | Noms explicites ? Fonctions courtes ? PEP 8 respecté ? | OK | noms métier (IndexTexte, AlerteStock), ruff vert |
| Correction | Cas limites traités ? Erreurs gérées par des exceptions métier ? Besoin de la user story couvert ? | OK | requête vide, mot inconnu, produit sans coopérative |
| Conception | Une responsabilité par classe ? Couches respectées (pas de règle métier dans l'API) ? Pas de duplication ? | OK | Observer : la commande ne connaît pas l'alerte ; index inversé isolé dans recherche.py |
| Sécurité | Entrées validées ? Aucun secret dans le code ? | OK | requête normalisée par mots_normalises ; aucun secret |
| Tests | Un test par scénario Gherkin ? Tests lisibles (AAA) ? CI et Quality Gate vertes ? | OK | tests du PO inchangés + 1 test ajouté (produit sans coopérative) |

## Relecture par l'IA (3e relecteur)

Prompt : « Relis ce diff comme un relecteur exigeant : lisibilité, cas limites, conception,
sécurité, tests. Au plus cinq remarques, classées par importance. » (US-33 et US-32)

1. US-32 : une alerte est recréée à chaque commande tant que le stock reste sous le seuil (doublons).
2. US-32 : `sur_commande_payee` ne vérifie pas que la commande est bien PAYEE.
3. US-33 : un produit renommé garde ses anciens mots dans l'index (pas de désindexation).
4. US-33 : la liste `MOTS_VIDES` est figée et incomplète (« pour », « sur », « avec »…).
5. US-32 : `alertes` est une liste publique modifiable.

- Ce que l'IA a signalé et que j'avais vu : rien (mon auto-revue avait tout noté OK).
- Ce que l'IA a signalé et que je n'avais pas vu : remarques 1 à 4. Acceptées, mais hors du
  périmètre des tests d'acceptation : notées pour un prochain sprint plutôt que corrigées ici.
- Ce que j'ai vu et que l'IA a manqué : rien de plus.
- Remarques de l'IA rejetées, et pourquoi : la 5, car `alerte.alertes` est imposé par le contrat
  du Product Owner (test d'acceptation de l'US-32).

L'approbation reste humaine : c'est moi qui ai décidé de fusionner.
