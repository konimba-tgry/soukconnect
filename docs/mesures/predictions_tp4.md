# Prédictions · TP4 (IA éteinte)

## Mes prédictions (avant de coder)

| Besoin de SoukConnect | Structure choisie | Opération dominante | Complexité prédite |
|---|---|---|---|
| Annuler la dernière modification du panier | | | O(1) |
| Préparer les commandes dans l'ordre d'arrivée | File | défiler la tête | O(1) |
| Retrouver un produit par sa référence (SKU) | | | O(n) |
| Retirer le premier élément d'une liste Python (`list.pop(0)`) | — | | O(n) |

Prédiction : si la recherche linéaire prend 1 unité pour 1 000 produits, elle prendra … unités pour 100 000.

## Correction

| Besoin de SoukConnect | Structure | Opération dominante | Complexité | Ma prédiction |
|---|---|---|---|---|
| Annuler la dernière modification du panier | Pile | dépiler le sommet | O(1) | juste |
| Préparer les commandes dans l'ordre d'arrivée | File | défiler la tête | O(1) | juste |
| Retrouver un produit par sa référence (SKU) | Table de hachage (`dict`) | chercher par clé | O(1) en moyenne | fausse |
| Retirer le premier élément d'une liste Python (`list.pop(0)`) | — | décaler tous les éléments suivants | O(n) | juste |

La recherche linéaire est en O(n) : 100 fois plus de produits, environ 100 fois plus de temps, soit environ 100 unités.

Mon erreur sur le SKU : j'ai pensé à une recherche qui lit les produits un par un (O(n)). Avec un dictionnaire, on va directement à la bonne case grâce à la clé : O(1). Ce n'est pas le besoin qui fixe la complexité, c'est la structure choisie.

## Mesures

Obtenues avec `python -m mesures.mesure_tp4` (médiane de 5 séries, en millisecondes).

| n | linéaire (ms) | index (ms) | pop(0) (ms) | popleft (ms) |
|---|---|---|---|---|
| 1 000 | 0.03378 | 0.00006 | 0.06640 | 0.02760 |
| 10 000 | 0.40232 | 0.00007 | 91.80580 | 0.25650 |
| 100 000 | 5.83012 | 0.00009 | 5421.09810 | 10.58790 |

## Interprétation

Quand n est multiplié par 10, par combien chaque temps est-il multiplié ?

| Colonne | 1 000 → 10 000 | 10 000 → 100 000 | Conclusion |
|---|---|---|---|
| Recherche linéaire | × 12 | × 14 | environ × 10 : O(n), conforme |
| Index (dict) | × 1 | × 1 | constant : O(1), conforme |
| Vider avec `pop(0)` | × 1 400 | × 59 | bien plus que × 10 : O(n²) |
| Vider avec `popleft` | × 9 | × 41 | O(n) en théorie ; à 100 000, la mémoire de la machine pèse |

- À 100 000 produits, l'index répond environ 65 000 fois plus vite que la recherche linéaire (5,83 ms contre 0,00009 ms).
- Un seul `pop(0)` paraît instantané : il décale n éléments, quelques microsecondes. Mais vider la liste, c'est n fois `pop(0)`, donc n × n = n² décalages. À 100 000 éléments : 5,4 secondes, contre 0,01 seconde avec `deque.popleft()`, qui ne décale rien.
- Les rapports mesurés ne tombent pas pile sur × 10 ou × 100 : la mémoire cache et les autres programmes de l'ordinateur perturbent les mesures, surtout pour les petites tailles. La tendance, elle, est nette.
