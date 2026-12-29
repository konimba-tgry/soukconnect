# Sprint du TP7

Projet individuel : je tiens tous les rôles de l'équipe (développeur et relecteur) ;
le Product Owner est l'enseignant, à travers le backlog et les tests d'acceptation du cours.

## Objectif du sprint

Permettre aux clients de retrouver un produit par mots-clés et prévenir les coopératives
avant la rupture de stock.

## Backlog du sprint

| US | Titre | Points | Développeur | Relecteur | Relecteur croisé | Branche | PR | État |
|---|---|---|---|---|---|---|---|---|
| US-33 | Recherche par mots-clés | 3 | Konimba | Konimba (auto-revue) | IA (zone verte) | feature/us-33-recherche | #8 | Fait |
| US-32 | Alerte de stock bas | 2 | Konimba | Konimba (auto-revue) | IA (zone verte) | feature/us-32-alerte-stock | #9 | Fait |

## Definition of Done

Tests verts (un par scénario) · lint propre · CI verte · Quality Gate réussie · revue faite avec la grille · IA.md à jour.

## Daily (5 minutes, à mi-séance)

| Membre | Hier / depuis le début | Aujourd'hui / d'ici la fin | Blocage |
|---|---|---|---|
| Konimba | Gabarits du sprint, protection de main, US-33 développée | US-32, conflit du README, revue | Quality Gate rouge sur chore/sprint (nouveau code non testé) : corrigé par des tests |

## Rétrospective

| Commencer | Arrêter | Continuer |
|---|---|---|
| Créer la branche avant d'écrire le moindre fichier | Pousser du code partagé sans ses tests (Quality Gate rouge) | Un commit par passage au vert ; tests d'acceptation d'abord |

Indicateur DORA du sprint : nombre de fusions sur `main` pendant la séance = 3 (#7, #8, #9), toutes passées par une pull request avec CI verte
