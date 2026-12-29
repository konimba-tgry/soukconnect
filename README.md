# SoukConnect

Plateforme SaaS de vente en ligne pour les coopératives d'artisans marocains.
Projet fil rouge du module M114 · Développement web et génie logiciel (INNIA, Settat).

## Auteur

| Nom            | Compte GitHub |
| -------------- | ------------- |
| Konimba SAMAKE | @konimba-tgry |

Projet réalisé individuellement · 1re année du cycle ingénieur · INNIA, Université Hassan 1er, Settat.

## Choix de la pile pour le TP8 (mini-ADR)

- **Décision** : API en FastAPI, dans la continuité du domaine écrit en Python aux TP2 à TP7.
- **Raisons** : validation et documentation OpenAPI intégrées (`/docs`) ; écosystème Python pour
  le volet IA ; aucun code métier à réécrire.
- **Conséquence** : le contrat d'API (montants en centimes, codes HTTP) est le même que celui de
  l'atelier A5 en NestJS.

## Installer

```bash
git clone https://github.com/konimba-tgry/soukconnect.git
cd soukconnect
python -m venv .venv
# Windows (PowerShell) : .venv\Scripts\Activate.ps1 · Linux / macOS : source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Lancer

| Pour…                       | Commande                                   | Puis ouvrir                |
| --------------------------- | ------------------------------------------ | -------------------------- |
| les tests et la couverture  | `python -m pytest --cov --cov-report=html` | `htmlcov/index.html`       |
| l'application               | `uvicorn soukconnect.api:app --reload`     | http://127.0.0.1:8000/     |
| la documentation de l'API   | (application lancée)                       | http://127.0.0.1:8000/docs |
| l'évaluation de l'assistant | `python -m mesures.evaluer_assistant`      |                            |
| les mesures du TP5          | `python -m mesures.bench_tp5`              | `docs/mesures/`            |

## API REST (`/api/v1`)

| Méthode | Ressource                                   | Action                              | Succès | Erreurs             |
| ------- | ------------------------------------------- | ----------------------------------- | ------ | ------------------- |
| GET     | `/produits?q=&categorie=&prixMin=&prixMax=` | Lister et filtrer (prix en centimes) | 200    | 422                 |
| GET     | `/produits/{sku}`                           | Détail d'un produit                 | 200    | 404                 |
| GET     | `/categories`                               | Arbre des catégories                | 200    |                     |
| POST    | `/paniers`                                  | Créer un panier                     | 201    |                     |
| POST    | `/paniers/{id}/lignes`                      | Ajouter un produit                  | 200    | 404, 409 stock, 422 |
| DELETE  | `/paniers/{id}/lignes/{sku}`                | Retirer un produit                  | 200    | 404                 |
| POST    | `/commandes`                                | Commander et payer                  | 201    | 400, 402 refus, 409 |
| GET     | `/commandes/{numero}`                       | Détail (en-tête `X-Client-Email`)   | 200    | 403, 404            |
| POST    | `/commandes/{numero}/expedition`            | Expédier (back-office)              | 200    | 409                 |
| DELETE  | `/commandes/{numero}`                       | Annuler                             | 204    | 409 déjà expédiée   |
| POST    | `/assistant/questions`                      | Question à l'assistant              | 200    | 422                 |

## Architecture

```mermaid
flowchart LR
    web[web/ · HTML, CSS, JS] -->|fetch JSON| api[api.py · routes, DTO]
    api --> services[service_commande · service_catalogue]
    services --> domaine[Domaine : Produit, Panier, Commande, Paiement…]
    services --> depots[depots.py · en mémoire]
    api --> assistant[assistant.py · RAG]
    assistant --> faq[(donnees/faq/*.md)]
```

Patterns utilisés : Strategy (remises, générateur de l'assistant), Factory (moyens de paiement),
Facade (`ServiceCommande`), Observer (alerte de stock), Command (annulation du panier),
Composite (catégories), Repository et DTO.

## Fonctionnalités

- Catalogue filtrable par mots-clés, catégorie et fourchette de prix ; panier ; commande et paiement
  (carte, virement, mobile, à la livraison) ; expédition et annulation (back-office).
- US-32 · Alerte de stock bas (moins de 5 unités) pour la coopérative
- US-33 · Recherche par mots-clés, sans accents ni majuscules
- Codes promo (kata TDD du TP6) : pourcentage, date d'expiration, montant minimum.

## Assistant client

Recherche des passages par TF-IDF dans `donnees/faq/`, puis réponse extractive citant sa source ;
refus poli sous un seuil de pertinence ; passages contenant des instructions filtrés (injection de
prompt). Option : générateur local Ollama (`GenerateurOllama`), aucune donnée ne quitte le poste.

Évaluation sur 14 questions de référence : hit@1 = 86 %, hit@3 = 100 % (seuils vérifiés par
`tests/test_assistant.py`).

## Qualité

Analyse SonarQube Cloud à chaque pull request (GitHub Actions, Python 3.12 et 3.15) : Quality Gate
« Sonar way » au vert, 193 tests, couverture ≈ 95 %.

![Tableau de bord SonarQube](docs/images/sonarqube-tp6.png)

## Limites connues

- Données en mémoire : tout est perdu au redémarrage (une base PostgreSQL viendrait derrière les dépôts).
- Pas d'authentification réelle : l'en-tête `X-Client-Email` simule l'identité.
- Accès concurrents au stock non protégés (une base ferait la réservation dans une transaction).
- Les codes promo ne sont pas encore exposés par l'API.

## Structure

```
soukconnect/   code de l'application (domaine, services, API, assistant)
tests/         tests automatisés (pytest)
web/           interface de la boutique (TP8)
donnees/       documents de la boutique et jeu d'évaluation de l'assistant
mesures/       scripts de mesure (TP4, TP5) et d'évaluation (TP8)
docs/          conception, mesures, revue de code, sprint
IA.md          journal d'utilisation de l'IA
```

## Avancement

- [x] TP1 · Environnement et Git
- [x] TP2 · Modèle objet
- [x] TP3 · Héritage et interfaces
- [x] TP4 · Structures linéaires
- [x] TP5 · Arbres et complexité
- [x] TP6 · Tests et qualité
- [x] TP7 · Travail collaboratif
- [x] TP8 · API web et volet IA
