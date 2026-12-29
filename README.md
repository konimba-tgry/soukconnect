# SoukConnect

Plateforme SaaS de vente en ligne pour les coopératives d'artisans marocains.
Projet fil rouge du module M114 · Développement web et génie logiciel (INNIA, Settat).

## Auteur

| Nom            | Compte GitHub |
| -------------- | ------------- |
| Konimba SAMAKE | @konimba-tgry |

Projet réalisé individuellement · 1re année du cycle ingénieur · INNIA, Université Hassan 1er, Settat.

## Installer le projet

```bash
git clone https://github.com/konimba-tgry/soukconnect.git
cd soukconnect
python -m venv .venv
# Windows (PowerShell) : .venv\Scripts\Activate.ps1
# Linux / macOS        : source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Lancer les tests

```bash
python -m pytest
```

## Structure du dépôt

```
soukconnect/   code de l'application (paquet Python)
tests/         tests automatisés (pytest)
web/           pages web (ateliers A1 à A3, interface du TP8)
docs/          conception, mesures, documentation
mesures/       scripts de mesure de performance (TP4, TP5)
IA.md          journal d'utilisation de l'IA
```

## Avancement

- [x] TP1 · Environnement et Git
- [x] TP2 · Modèle objet
- [x] TP3 · Héritage et interfaces
- [x] TP4 · Structures linéaires
- [x] TP5 · Arbres et complexité
- [x] TP6 · Tests et qualité
- [ ] TP7 · Travail collaboratif
- [ ] TP8 · API web et volet IA

## Qualité (TP6)

Analyse SonarQube Cloud à chaque pull request (GitHub Actions) : Quality Gate « Sonar way » au vert,
couverture des tests ≈ 93 %.

![Tableau de bord SonarQube](docs/images/sonarqube-tp6.png)

## Fonctionnalités

- US-32 · Alerte de stock bas (moins de 5 unités) pour la coopérative
- US-33 · Recherche par mots-clés, sans accents ni majuscules
