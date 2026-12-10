# Sprint 3 — Menus, notifications et livrables finaux — 10/12/2026

- **Objectif du sprint** : l'intendant compose les menus d'un cycle de 2 semaines à partir des
  recettes validées, les usagers consultent le menu du jour, et tous les livrables du projet sont
  prêts pour la présentation du 17/12.
- **Scrum Master du sprint** : Younes Ben Dhiab
- **Capacité** : 4 × 3 h = **12 h**, plus les heures hors séance du 09/12 *(à renseigner)*
- **Engagement** : 29 points

C'est la dernière séance de travail : la séance du 17/12 est réservée à la présentation finale. Le
code, les documents de suivi, le rapport, la démo et la présentation sont donc terminés le 10/12.
Le travail de préparation du 09/12 au soir (T-32 et brouillons des livrables) compte dans ce sprint.

## 1. Stories engagées

| Story | Intitulé | Pts | Responsable | Statut en fin de sprint |
| --- | --- | --- | --- | --- |
| S-09 | Composition d'un menu | 5 | Younes Ben Dhiab | livrée, à valider par le PO le 17/12 |
| S-10 | Recettes validées uniquement dans un menu | 1 | Younes Ben Dhiab | livrée, à valider par le PO le 17/12 |
| S-11 | Menu sur un cycle de 2 semaines | 5 | Younes Ben Dhiab | livrée, à valider par le PO le 17/12 |
| S-12 | Consultation du menu du jour | 2 | Younes Ben Dhiab | livrée, à valider par le PO le 17/12 |
| S-13 | Coût total d'un menu | 2 | Younes Ben Dhiab | livrée, à valider par le PO le 17/12 |
| S-15 | Allergènes d'un menu | 2 | Younes Ben Dhiab | livrée, à valider par le PO le 17/12 |
| S-16 | Export PDF du menu | 3 | Aziz Mdallel | livrée, à valider par le PO le 17/12 |
| S-19 | Nutrition approximative d'un menu | 3 | Younes Ben Dhiab | livrée, à valider par le PO le 17/12 |
| S-14 | Notification d'ingrédient manquant pour un menu | 3 | Aziz Mdallel | livrée, à valider par le PO le 17/12 |
| S-20 | Consultation des notifications | 3 | Aziz Mdallel | livrée, à valider par le PO le 17/12 |

**Total engagé : 29 pts — Total livré (vélocité) : <V> pts**

Ordre de repli si le temps manque : S-20, puis S-14, passent dans les perspectives du rapport. S-21
et S-22 (`Could`) restent au backlog.

## 2. Tâches

Chaque issue décrit son contrat (champs, routes, variables de template, tests) et la ligne
`Blocked by` dit ce qu'elle attend.

| Tâche | Story | Assigné | Bloquée par | Est. (h) | Réel (h) | Statut |
| --- | --- | --- | --- | --- | --- | --- |
| T-32 Modèle Menu et composition ([#77](https://github.com/bendhiab-younes/resto_crous_project/issues/77)) | S-09, S-10, S-11 | Younes Ben Dhiab | — | | | fait |
| T-33 Menu du jour ([#78](https://github.com/bendhiab-younes/resto_crous_project/issues/78)) | S-12 | Younes Ben Dhiab | T-32 | | | fait |
| T-34 Calculs d'un menu ([#79](https://github.com/bendhiab-younes/resto_crous_project/issues/79)) | S-13, S-15, S-19 | Younes Ben Dhiab | — | | | fait |
| T-35 Calculs sur les pages des menus ([#80](https://github.com/bendhiab-younes/resto_crous_project/issues/80)) | S-13, S-15, S-19 | Younes Ben Dhiab | T-32, T-33, T-34 | | | fait |
| T-36 PDF d'un menu ([#81](https://github.com/bendhiab-younes/resto_crous_project/issues/81)) | S-16 | Aziz Mdallel | T-32 | | | fait |
| T-37 Notification d'ingrédient manquant ([#82](https://github.com/bendhiab-younes/resto_crous_project/issues/82)) | S-14 | Aziz Mdallel | T-32 | | | fait |
| T-38 Consultation des notifications ([#83](https://github.com/bendhiab-younes/resto_crous_project/issues/83)) | S-20 | Aziz Mdallel | T-37 | | | fait |
| T-39 Pages des menus ([#84](https://github.com/bendhiab-younes/resto_crous_project/issues/84)) | S-09, S-12 | Adam Youssef--Muzzi | T-32, T-33 | | | fait |
| T-40 UML menus et notifications ([#85](https://github.com/bendhiab-younes/resto_crous_project/issues/85)) | S-09, S-14 | Adam Youssef--Muzzi | — | | | en revue |
| T-16 Tests de S-07 et S-08 (reportée) | S-07, S-08 | Youssef Essid | — | 1 | | fait |
| T-17 CR, revue et rétrospectives | — | Younes Ben Dhiab | — | 0.5 | | en cours |
| T-18 Stabilisation et rapport de tests du sprint 3 | — | Youssef Essid | tout le code | 3 | | fait |
| T-19 Scénario de la démo finale | — | Younes Ben Dhiab | T-35 | 2 | | en cours |
| T-20 Présentation finale | — | toute l'équipe | T-19 | 3 | | en cours |
| T-21 Rapport final | — | Aziz Mdallel, Adam Youssef--Muzzi | T-17 | 4 | | en cours |

T-34, prévue pour Youssef Essid, a été reprise par Younes Ben Dhiab le 10/12.

**Total estimé : *à renseigner* — Total réel : *à renseigner* — Écart : *à renseigner***

## 3. Déroulé de la séance du 10/12

| Horaire | Quoi | Qui |
| --- | --- | --- |
| 0:00 – 0:10 | Mise à jour : `git switch dev && git pull`, `pip install -r requirements.txt`, supprimer `resto.db` | tous |
| 0:10 – 2:00 | Développement : chacun sur ses issues, dans l'ordre des dépendances | tous |
| 2:00 – 2:15 | Heures réelles de chaque tâche sur le board, rétrospectives des sprints 2 et 3 | tous |
| 2:15 – 2:45 | Livrables : rapport de tests (T-18), scénario de démo (T-19), présentation (T-20), rapport final (T-21), CR de la séance | chacun sa partie |
| 2:45 – 3:00 | Gel : derniers merges, `dev` aligné sur `main`, export du backlog, tag `v1.0`, répétition de la démo | Younes, Aziz pour l'export |

## 4. Démo au PO

La démo finale du 17/12 tient lieu de démo du sprint 3. Scénario : `docs/rapport/scenario-demo.md`
(T-19).

## 5. Tests

Résultats détaillés : `docs/tests/sprint-3.md` (T-18).

| Indicateur | Valeur |
| --- | --- |
| Cas de test exécutés sur S-09 à S-20 | 73, tous réussis |
| Tests passants / total | 236 / 236 (`main` au commit `ffd35e3`) |
| Bugs trouvés | aucun nouveau ; B-01 à B-04 du sprint 2 restent ouverts |
| Bugs corrigés dans le sprint | 0 |

## 6. Bilan chiffré

| Indicateur | Planifié | Réalisé |
| --- | --- | --- |
| Points | 29 | |
| Heures | | |
| Stories terminées | 10 | |

Explication des écarts : …

## 7. Rétrospective

| Ce qui a bien marché | Ce qui a posé problème |
| --- | --- |
| | |

## 8. Décisions de planification (09/12/2026)

| Décision | Choix | Pourquoi |
| --- | --- | --- |
| Dernier sprint | Tout le reste du backlog `Must` et `Should` en un sprint | La séance du 17/12 est réservée à la présentation |
| Cycle de 2 semaines | Un menu par jour, `semaine_cycle` déduite de la parité de la semaine ISO | Suit le diagramme de classes (`jour`, `semaineCycle`) sans saisie supplémentaire |
| Nutrition d'un menu (S-19) | Moyenne des valeurs pour 100 g des 5 recettes | La story demande une valeur approximative |
| Questions ouvertes au PO | Comportement actuel conservé | Pas de réponse lors de la réunion du 09/11 (`docs/reunions/CR-S2-revue.md`) |
