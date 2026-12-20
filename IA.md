# Journal IA

Règle d'or : je dois pouvoir expliquer chaque ligne que je commite.
Une entrée par usage en zone orange (et par usage notable en zone verte).

| Date | TP | Outil | Prompt (résumé) | Gardé | Modifié ou rejeté, et pourquoi | Vérifié par |
|---|---|---|---|---|---|---|
| 2026-12-19 | TP1 | Claude Code | « Pourquoi mes tests ne passent pas ? » (zone verte) | Renommage outil.py → outils.py, point en trop retiré du pyproject.toml, ordre des imports du test | Rien | python -m pytest, ruff check |
| 2026-12-20 | TP2 | Claude Code | « Écris les classes du TP2 et explique-les-moi » (zone orange, accord de l'enseignant) | Exceptions, Cooperative, Produit, Client, Panier, Commande, démo et leurs tests ; Client et méthodes du Panier écrits d'après le contrat et les tests du cours | Ajout de `# noqa: N818` sur ErreurSoukConnect : Ruff exige un suffixe « Error », nom français gardé volontairement | python -m pytest (52 tests), ruff check, ruff format --check, relecture expliquée ligne à ligne |
| 2026-12-20 | TP2 | Claude Code | Audit : « Modélise les produits et les paiements de SoukConnect en Python orienté objet » | Rien : code rejeté | Prix en float (centimes qui dérivent) → Decimal ; stock modifiable par set_stock sans contrôle → reserver/liberer qui vérifient ; GestionnaireBoutique fourre-tout (produits, clients, e-mails, taxes, base de données) → une classe par responsabilité ; héritage sur 4 niveaux (Item → Product → PhysicalProduct → ArganOilProduct) → une classe Produit ; getters/setters partout → @property ; if method == "card" / "cash" → polymorphisme (TP3) ; noms vagues (data, Item) → noms métier | Comparaison avec mon modèle du TP2 |
| 2026-12-20 | TP3 | Claude Code | « Écris les étapes du TP3 et explique-les-moi » (zone orange, accord de l'enseignant) | Hiérarchie Produit / ProduitEnStock / ProduitSurMesure / ProduitNumerique, moyens de paiement, remises, commande polymorphe, diagramme hierarchie.md ; ProduitSurMesure, ProduitNumerique, PaiementVirement et PaiementLivraison écrits d'après le contrat et les tests du cours | Rien | python -m pytest (82 tests), ruff check, ruff format --check |
