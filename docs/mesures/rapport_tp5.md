# Rapport de mesures · TP5

Auteur : Konimba SAMAKE · Date : 2026-12-20 · Machine : processeur Intel Core i7-12700H, mémoire 16 Go, Python 3.13

## 1. Prédictions (écrites AVANT de lancer le script, IA éteinte)

| Opération | Complexité prédite | Temps prédit pour n = 100 000 si n = 1 000 prend 1 unité |
|---|---|---|
| Filtre linéaire d'une fourchette de prix | O(n) | 100 unités |
| Recherche dans l'arbre binaire (prix aléatoires) | O(log n) | 1,7 unité |
| Liste triée + bisect | O(n²) | 10 000 unités |
| Construction de l'arbre avec des prix déjà triés | O(n) | doubler n multiplie le temps par 100 |

## 2. Mesures

Tableau affiché par `python -m mesures.bench_tp5` (médiane de 5 séries, 20 fourchettes d'environ 10 produits, temps par requête). Données brutes : [resultats_tp5.csv](resultats_tp5.csv).

| n | hauteur de l'arbre | linéaire (ms) | arbre (ms) | bisect (ms) |
|---|---|---|---|---|
| 1 000 | 23 | 0.0615 | 0.0022 | 0.0005 |
| 10 000 | 30 | 0.6860 | 0.0025 | 0.0008 |
| 100 000 | 39 | 7.6229 | 0.0024 | 0.0010 |

Arbre dégénéré (prix insérés dans l'ordre croissant) :

| n | hauteur | construction (ms) |
|---|---|---|
| 1 000 | 1 000 | 47.5 |
| 2 000 | 2 000 | 199.7 |
| 4 000 | 4 000 | 782.4 |

![Courbe temps = f(n)](courbe_tp5.png)

## 3. Comparaison prédiction / mesure

| Opération | Prédit | Mesuré (1 000 → 100 000) | Complexité réelle | Ma prédiction |
|---|---|---|---|---|
| Filtre linéaire | O(n), 100 unités | × 124 | O(n) | juste |
| Arbre binaire | O(log n), 1,7 unité | × 1,1 (hauteur × 1,7) | O(h + k), soit O(log n + k) | juste |
| Liste triée + bisect | O(n²), 10 000 unités | × 2 | O(log n + k) | fausse |
| Arbre dégénéré | O(n), × 100 quand n double | × 4,2 puis × 3,9 quand n double | O(n²) | fausse |

Mes erreurs :

- bisect coupe la liste triée en deux à chaque étape, comme quand on cherche un mot dans un dictionnaire papier : O(log n), pas O(n²).
- Dans l'arbre dégénéré, chaque insertion parcourt toute la branche déjà construite : 1 + 2 + … + n ≈ n²/2 pas. Doubler n multiplie donc le temps par 4, pas par 2 (O(n)) ni par 100.

## 4. Interprétation

1. Le filtre linéaire suit bien sa prédiction : son temps est multiplié par 11 chaque fois que n est multiplié par 10 (× 124 de 1 000 à 100 000), ce qui donne une droite de pente 1 sur la courbe log-log. La hauteur de l'arbre aléatoire suit aussi la prédiction en O(log n) : elle passe de 23 à 39, soit × 1,7. En revanche, le temps de recherche dans l'arbre reste presque constant (0,0022 à 0,0024 ms), et bisect ne fait que doubler : leur courbe est presque horizontale.
2. Les écarts viennent des constantes. Pour l'arbre et bisect, l'essentiel du temps n'est pas la descente (une vingtaine de comparaisons) mais le coût fixe de chaque appel Python, des comparaisons de `Decimal` et de la construction de la liste des k ≈ 10 résultats : ce coût ne dépend pas de n et masque le facteur 1,7. Pour le filtre linéaire, le rapport mesuré (× 11 au lieu de × 10) s'explique par le cache du processeur : 100 000 produits ne tiennent plus dans la mémoire la plus rapide.
3. Pour l'écran « produits entre 100 et 300 DH », je recommande un index trié : à 100 000 produits, l'arbre binaire répond environ 3 000 fois plus vite que le filtre linéaire (0,0024 ms contre 7,6 ms). C'est vrai seulement si l'arbre reste équilibré : les mesures de l'arbre dégénéré montrent qu'avec des prix insérés dans l'ordre, la hauteur vaut n et tout redevient lent (O(n) par recherche, O(n²) pour la construction). Il faut donc un arbre auto-équilibré, ou bien une liste triée avec bisect, la plus rapide ici, si le catalogue change rarement (une insertion dans une liste triée coûte O(n)).
