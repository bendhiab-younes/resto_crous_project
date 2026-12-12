# Documentation du projet

Index de toute la documentation. Sur le board, la vue **Rendus** du
[GitHub Project](https://github.com/users/bendhiab-younes/projects/1) donne une carte par rendu,
avec son lien. Le dépôt est la **référence unique** pour les rendus : ce qui
n'est pas ici (ou exporté ici depuis le board GitHub Projects) n'existe pas pour l'évaluation.

## Conduite du projet

| Document | Contenu |
| --- | --- |
| [`backlog/`](backlog/) | Epics, user stories, sprints, tâches — export CSV du board GitHub Projects |
| [`github-project.md`](github-project.md) | Configuration et règles d'utilisation du GitHub Project |
| [`checklist.md`](checklist.md) | Ce qu'il reste à faire : calendrier, plan de développement, rendus |
| [`sprints/`](sprints/) | Une page par sprint : objectif, engagement, tâches, vélocité, rétrospective |
| [`reunions/`](reunions/) | Comptes rendus de réunions (PO et internes) |
| [`definition-of-done.md`](definition-of-done.md) | Critères de « terminé » et Definition of Ready |
| [`roles.md`](roles.md) | Rôles Scrum et responsabilités transverses |
| [`planning-gantt.md`](planning-gantt.md) | Planning prévisionnel, chemin critique, risques |
| [`guide-demarrage.md`](guide-demarrage.md) | Installer le projet, savoir qui fait quoi, livrer une tâche |
| [`../CONTRIBUTING.md`](../CONTRIBUTING.md) | Workflow git, conventions, revue de code |

## Technique

| Document | Contenu |
| --- | --- |
| [`uml/`](uml/) | Cas d'usage, classes, séquence du workflow de validation |
| [`adr/`](adr/) | Décisions d'architecture (ADR) |
| [`tests/`](tests/) | Stratégie de test et rapports par sprint |

## Rendu final

| Document | Contenu |
| --- | --- |
| [`rapport/plan-du-rapport.md`](rapport/plan-du-rapport.md) | Plan du rapport et correspondance rendu → source |
| [`rapport/rapport-final.md`](rapport/rapport-final.md) | Rapport final (T-21) |
| [`rapport/scenario-demo.md`](rapport/scenario-demo.md) | Scénario de la démo finale (T-19) |

## Correspondance rendus attendus → livrables

| Rendu attendu | Où il se trouve | État |
| --- | --- | --- |
| Code + git + documentation | dépôt, `CONTRIBUTING.md`, `docs/` | fait : S-01 à S-20 sur `main`, 237 tests |
| Rapport | `docs/rapport/rapport-final.md` | fait, rétrospective à valider par l'équipe |
| Modélisation UML ou Gantt | `docs/uml/`, `docs/planning-gantt.md` | fait, à jour des menus et notifications (T-40) |
| Rapports de tests | `docs/tests/` | fait : sprints 1, 2 et 3 |
| Comptes rendus de réunions | `docs/reunions/` | fait : cadrage, 06/11, 09/11, 10/12 |
| Définition des sprints et estimations | `docs/sprints/`, `docs/backlog/` | fait, backlog exporté le 12/12 ; heures réelles non suivies |
| Rétrospective du projet | rétros de sprint + section 10 du rapport | brouillon, à valider par l'équipe |
| Démo | `docs/rapport/scenario-demo.md` (T-19) | fait, vérifié le 10/12 ; à répéter avant le 17/12 |
| Présentation | `docs/rapport/presentation-finale.pdf` (T-20) | à exporter des slides |

## Conventions d'écriture

- Un document par sujet, nommé en kebab-case, en **français**.
- Les documents de suivi (CR, pages de sprint, rapports de tests) sont remplis **pendant** la
  séance concernée, jamais reconstitués après coup.
- Les templates (`TEMPLATE-*.md`) ne sont pas modifiés directement : on les **copie**.
- Tout document est référencé depuis cet index.
