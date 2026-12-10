# Rapport final — Gestionnaire de menus et de recettes

> **État du document :** brouillon évolutif de T-21.  
> Le projet étant encore en cours, les informations non présentes dans le dépôt ou le board
> restent explicitement marquées « à renseigner » plutôt que reconstituées.

## 1. Présentation du projet

Le projet consiste à développer un gestionnaire de menus et de recettes pour un restaurant
universitaire. Le produit doit permettre de gérer les ingrédients, créer des recettes, calculer
leur coût, leur nutrition et leurs allergènes, puis les intégrer dans des menus.

Le périmètre prévu comprend également :

- l'authentification et les rôles `CHEF`, `INTENDANT` et `GESTION_CENTRALE` ;
- le workflow de proposition, validation ou refus d'une recette ;
- la simulation du stock ;
- la composition de menus sur un cycle de deux semaines ;
- la consultation du menu du jour par les usagers ;
- l'export PDF des menus et des recettes ;
- une API destinée à un site externe.

L'équipe est composée de Younes Ben Dhiab (Scrum Master, développement, qualité), Adam
Youssef--Muzzi (documentation et modélisation), Aziz Mdallel (outils de suivi et backlog) et
Youssef Essid (tests). L'enseignant joue le rôle de Product Owner.

## 2. Organisation et processus

Le projet est conduit avec Scrum adapté au contexte du TP : une séance correspond à un sprint.
L'équipe utilise GitHub Issues et GitHub Projects pour le backlog, les statuts, les estimations et
les affectations. Le dépôt GitHub constitue la référence du code et de la documentation.

Le workflow retenu impose :

1. une branche par story ou tâche ;
2. un identifiant `S-xx` ou `T-xx` dans la branche, les commits et la pull request ;
3. une pull request vers `main` ;
4. une relecture et une approbation avant le merge ;
5. des tests nominaux et d'erreur pour chaque story livrée ;
6. la mise à jour de la documentation et du board à la clôture du sprint.

La Definition of Done exige notamment que les critères d'acceptation soient satisfaits, que les
tests passent, que le résultat soit consigné et que la story soit démontrable au PO.

## 3. Backlog produit

Le backlog comporte huit epics :

| Epic | Sujet | Priorité |
| --- | --- | --- |
| E1 | Recettes | Must |
| E2 | Menus | Must |
| E3 | Workflow de validation | Must |
| E4 | Stocks (simulation) | Must |
| E5 | Allergènes et nutrition | Must |
| E6 | Notifications | Should |
| E7 | Export et API | Must |
| E8 | Utilisateurs et sécurité | Must |

Il comprend 22 stories, de S-01 à S-22, pour un total de 68 points. Les stories Must portent le
parcours critique ingrédients → recettes → calculs → validation → menus. Les stories S-21 et S-22
restent au backlog avec la priorité `Could`.

Les exports détaillés sont disponibles dans [`docs/backlog/`](../backlog/). Le board GitHub
Projects reste la source de vérité ; les CSV sont des exports à mettre à jour à la clôture des
sprints.

## 4. Modélisation

Les diagrammes Mermaid du projet décrivent :

- les acteurs et cas d'utilisation dans [`docs/uml/cas-usage.md`](../uml/cas-usage.md) ;
- les entités et relations dans [`docs/uml/classes.md`](../uml/classes.md) ;
- le workflow de validation dans [`docs/uml/sequence-validation.md`](../uml/sequence-validation.md).

Les choix structurants sont les suivants :

- les propriétés nutritionnelles, le coût et les allergènes d'une recette sont dérivés de ses
  lignes d'ingrédients ;
- `LigneRecette` porte la quantité et relie une recette à un ingrédient ;
- `Stock` est séparé de `Ingredient` afin de conserver une simulation remplaçable ;
- le statut d'une recette suit le cycle `BROUILLON` → `A_VALIDER` → `VALIDEE` ou `REFUSEE` ;
- un menu complet contient deux protéines, un féculent, un légume et un plat végétarien.

Les diagrammes devront être réactualisés si le modèle évolue pendant les derniers sprints.

## 5. Planification

Le planning initial prévoyait cinq sprints de développement et un sprint de clôture. Le démarrage
tardif a conduit l'équipe à revoir le calendrier et à conserver le backlog complet de 68 points
avec un risque explicitement assumé.

Le chemin critique identifié est :

```text
S-02 ingrédients → S-03 recettes → S-04 calculs → S-08 validation
                                      → S-09/S-11 menus → S-16 PDF
```

Le calendrier effectivement suivi compte trois sprints de développement, d'une séance chacun, suivis
d'une séance de présentation ([`docs/sprints/README.md`](../sprints/README.md)) :

| Sprint | Séance | Objectif | Points engagés |
| --- | --- | --- | ---: |
| 0 | 17/09 → 06/11 | Cadrage : dépôt, stack, outils de suivi, règles d'équipe | 0 |
| 1 | 06/11 | Connexion et ingrédients (S-01, S-02) | 10 |
| 2 | 09/11 | Recettes, rôles, stock et validation (S-03 à S-08) | 24 |
| 3 | 10/12 | Menus, notifications et livrables finaux (S-09 à S-16, S-19, S-20) | 29 |
| 4 | 17/12 | Présentation finale | 0 |

La capacité est calculée par la formule de [`docs/sprints/README.md`](../sprints/README.md) :
nombre de membres présents × (durée de la séance + heures hors séance).

| Élément | Valeur |
| --- | --- |
| Capacité totale réellement disponible | Sprint 0 : non renseignée. Sprints 1 à 3 : 4 × 3 h = 12 h par séance, soit 36 h en séance, plus les heures hors séance (*à renseigner*) |
| Date réelle de fin | Fin du développement prévue le 10/12/2026, présentation le 17/12/2026 ; date réelle *à renseigner* |
| Vélocité par sprint | Sprint 1 : 10 points. Sprint 2 : 24 points. Sprint 3 : *à renseigner* |
| Écart entre planning prévu et planning réel | Voir ci-dessous |

Écarts constatés entre le planning et le déroulement :

- **Sprint 1** : le plan d'origine (12,5 h de tâches pour 12 h de capacité) dépassait la capacité.
  S-03 et les tâches T-13 à T-16 ont été reportées au sprint 2
  ([`sprint-1.md`](../sprints/sprint-1.md)).
- **Sprint 2** : prévu à 13 points (S-03, S-04, S-07), l'engagement a été porté à 24 points le
  09/11 en avançant S-05, S-06 et S-08 ; S-17 et S-18 ont été livrées en plus, sans être engagées
  ([`sprint-2.md`](../sprints/sprint-2.md)). T-16 a été replanifiée au sprint 3.
- **Sprint 3** : décision du 09/12 de placer tout le reste du backlog `Must` et `Should` dans un
  seul sprint, la séance du 17/12 étant réservée à la présentation. En cas de manque de temps, S-20
  puis S-14 passent dans les perspectives ; S-21 et S-22 (`Could`) restent au backlog
  ([`sprint-3.md`](../sprints/sprint-3.md)).
- L'écart en heures entre l'estimé et le réel ne peut pas être calculé : les heures réelles ne sont
  renseignées dans aucune page de sprint (*à renseigner*).

## 6. Déroulement des sprints

### Sprint 0 — Cadrage

Le sprint 0 a produit le dépôt, le workflow Git, le backlog initial, le GitHub Project, la
Definition of Done, les rôles, la première modélisation UML et le choix de la stack. Les tâches
T-01 à T-04 sont indiquées comme terminées dans [`docs/sprints/sprint-0.md`](../sprints/sprint-0.md).

Les difficultés constatées sont le démarrage tardif, l'absence initiale de capacité mesurée, le
remplacement de Notion par GitHub Projects et le retard de mise à disposition du dépôt au PO.

| Élément | Résultat |
| --- | --- |
| Tâches terminées | 4 sur 4 (T-01 à T-04), aucun report |
| Heures estimées | 5 h |
| Heures réelles | *à renseigner* |
| Actions de rétrospective pour le sprint 1 | 5, toutes vérifiées au sprint 1 ([`sprint-1.md`](../sprints/sprint-1.md)) |

### Sprint 1 — Connexion et ingrédients

Le sprint 1 a été recentré sur S-01 et S-02, pour un engagement de 10 points. S-03 a été déplacée
au sprint 2 car elle dépend de S-02 et que la charge initiale dépassait la capacité prévue.

Pour travailler en parallèle sans attendre le code des autres, chaque tâche a reçu un contrat écrit
dans son issue (champs, routes, variables de template, signatures), ce qui a permis à chacun de
développer sur sa propre branche.

| Élément | Résultat |
| --- | --- |
| Stories terminées au sens de la Definition of Done | 2 sur 2 (S-01, S-02) |
| Vélocité | 10 points |
| Heures estimées / réelles | 8,5 h / *à renseigner* |
| Tests exécutés et passants | 39 sur 39 pour le périmètre du sprint, plus 35 tests en avance sur S-03 et S-04, soit 74 au total ([`docs/tests/sprint-1.md`](../tests/sprint-1.md)) |
| Anomalies | 2 trouvées, 2 corrigées dans le sprint (B-01 majeure, B-02 mineure) |
| Retours du PO | validées le 09/11/2026, sans changement demandé ([`CR-S2-revue.md`](../reunions/CR-S2-revue.md)) |

Le 08/11, la répartition a été modifiée : Younes Ben Dhiab a pris le code du chemin critique, et
les autres membres des tâches indépendantes en avance de phase (pages, calculs de recette, export
PDF de la recette).

### Sprint 2 — Recettes, rôles, stock et validation

Prévu à 13 points (S-03, S-04, S-07), l'engagement a été porté à 24 points le 09/11 : S-03 était
déjà livrée, et S-05, S-06 et S-08 ont été avancées. S-17 (PDF d'une recette) et S-18 (coût et
allergènes pendant la validation) ont été livrées en plus.

| Élément | Résultat |
| --- | --- |
| Stories terminées au sens de la Definition of Done | 6 sur 6 (S-03 à S-08) |
| Vélocité | 24 points |
| Heures estimées / réelles | *à renseigner* / *à renseigner* (T-23 à T-31 créées sans estimation en heures) |
| Tests exécutés et passants | 158 sur 158 selon la page de sprint ([`sprint-2.md`](../sprints/sprint-2.md)) ; le rapport de tests, complété par T-16, compte 143 cas sur 143 pour le périmètre S-02 à S-08 et 215 tests réussis sur toute la suite relancée le 10/12/2026 ([`docs/tests/sprint-2.md`](../tests/sprint-2.md)) |
| Anomalies | 4 comportements relevés (B-01 à B-04), 0 corrigé dans le sprint |
| Retours du PO | validées le 09/11/2026, sans changement demandé |

Quatre comportements restent à arbitrer avec le PO (B-01 à B-04 du rapport de tests), ainsi que le
rôle « administrateur » de S-05. La comparaison de S-07 et S-08 à leurs critères (T-16) a été
replanifiée au sprint 3.

### Sprint 3 — Menus, notifications et livrables finaux

Dernier sprint de développement, le 10/12/2026 : la séance du 17/12 est réservée à la présentation.
L'objectif est que l'intendant compose les menus d'un cycle de deux semaines à partir des recettes
validées, que les usagers consultent le menu du jour et que tous les livrables soient prêts
([`docs/sprints/sprint-3.md`](../sprints/sprint-3.md)).

Engagement : 29 points sur 10 stories, pour une capacité de 12 h en séance plus les heures hors
séance du 09/12 (*à renseigner*) :

| Responsable | Stories | Points |
| --- | --- | ---: |
| Younes Ben Dhiab | S-09, S-10, S-11, S-12 | 13 |
| Youssef Essid | S-13, S-15, S-19 | 7 |
| Aziz Mdallel | S-14, S-16, S-20 | 9 |

Décisions de planification du 09/12 :

- le cycle de deux semaines est déduit de la parité de la semaine ISO du jour du menu, sans saisie
  supplémentaire ;
- la nutrition d'un menu (S-19) est la moyenne des valeurs pour 100 g de ses cinq recettes ;
- les questions ouvertes au PO, restées sans réponse le 09/11, conservent le comportement actuel.

| Élément | Résultat |
| --- | --- |
| Stories terminées au sens de la Definition of Done | *à renseigner* |
| Vélocité | *à renseigner* |
| Heures estimées / réelles | *à renseigner* / *à renseigner* |
| Tests exécutés et passants | *à renseigner* (rapport `docs/tests/sprint-3.md` à produire par T-18) |
| Retours du PO | *à renseigner* (démo finale du 17/12) |

## 7. Suivi quantitatif

Les valeurs planifiées proviennent du planning révisé le 06/11 ([`docs/sprints/README.md`](../sprints/README.md)).
Les valeurs réalisées ne doivent pas être déduites des commits : elles doivent venir du board et
des pages de sprint.

| Sprint | Points planifiés | Points réalisés | Heures planifiées | Heures réelles | Vélocité |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 5 | *à renseigner* | — |
| 1 | 10 | 10 | 8.5 | *à renseigner* | 10 |
| 2 | 24 | 24 | *à renseigner* | *à renseigner* | 24 |
| 3 | 29 | *à renseigner* | *à renseigner* | *à renseigner* | *à renseigner* |
| 4 | 0 | — | — | — | — |
| **Total** | **63** | ***à renseigner*** | ***à renseigner*** | ***à renseigner*** | — |

Le sprint 2 était prévu à 13 points au planning du 06/11 ; l'équipe l'a porté à 24 points au
planning du 09/11. Le sprint 4 (17/12) est réservé à la présentation finale.

Les sprints 1 à 3 engagent 63 points au total. S-17 (3 points) et S-18 (2 points), livrées au
sprint 2 sans y être engagées, ne figurent dans l'engagement d'aucun sprint ; S-21 et S-22
(`Could`) restent au backlog.

Autres indicateurs issus des pages de sprint :

| Sprint | Stories engagées | Stories terminées | Tâches reportées |
| --- | ---: | ---: | --- |
| 0 | 0 (4 tâches) | 4 tâches sur 4 | aucune |
| 1 | 2 | 2 | S-03, T-13 à T-16 (sorties au planning) |
| 2 | 6 | 6 | T-16 |
| 3 | 10 | *à renseigner* | *à renseigner* |

La capacité de 12 h par séance est connue pour les sprints 1 à 3, mais les heures hors séance et
les heures réelles ne sont renseignées dans aucune page : le rapport entre charge et capacité ne
peut pas encore être calculé.

> Le planning initial de l'export [`docs/backlog/sprints.csv`](../backlog/sprints.csv) prévoyait
> 15, 19, 20 et 14 points pour les sprints 1 à 4, puis un sprint 5. Cet écart avec le planning
> révisé le 06/11 doit être expliqué dans le bilan final.

## 8. Réalisation technique

La stack retenue est Python 3.12, FastAPI, SQLAlchemy, SQLite, Jinja2 et pytest. La décision et
ses conséquences sont décrites dans [`docs/adr/0001-choix-de-la-stack.md`](../adr/0001-choix-de-la-stack.md).

L'application est organisée autour de :

- [`app/main.py`](../../app/main.py), qui crée l'application, initialise la base et monte les
  routeurs ;
- [`app/database.py`](../../app/database.py), qui fournit SQLAlchemy, les sessions et l'activation
  des clés étrangères SQLite ;
- [`app/models/`](../../app/models/), qui contient les modèles métier ;
- [`app/routers/`](../../app/routers/), qui porte les parcours HTTP ;
- [`app/templates/`](../../app/templates/), qui contient le front Jinja2 ;
- [`tests/`](../../tests/), qui contient les tests unitaires et d'intégration.

Les premières difficultés techniques ont porté sur la gestion des sessions serveur, la validation
des formulaires, la protection des pages et la conservation des données saisies lors d'une erreur.
Les difficultés et corrections restantes devront être ajoutées à partir des rapports de tests.

## 9. Tests et qualité

La stratégie prévoit trois niveaux :

1. tests unitaires des calculs métier ;
2. tests d'intégration des routes et de la persistance ;
3. tests manuels des scénarios présentés au PO.

Les tests automatisés sont nommés avec les identifiants `TC-Sxx-yy`. Les résultats détaillés
doivent être consignés dans un rapport par sprint sous [`docs/tests/`](../tests/).

Les règles appliquées viennent de [`docs/tests/README.md`](../tests/README.md) : au moins un cas
nominal et un cas d'erreur par story livrée, et priorité aux calculs métier, qui portent le risque
de résultats faux silencieux.

Résultats par rapport de tests :

| Rapport | Périmètre | Cas exécutés | Réussis | Échoués | Anomalies trouvées / corrigées |
| --- | --- | ---: | ---: | ---: | --- |
| [Sprint 1](../tests/sprint-1.md) | S-01, S-02, T-22 | 39 (74 avec les tests en avance sur S-03 et S-04) | 39 (74) | 0 | 2 / 2 |
| [Sprint 2](../tests/sprint-2.md) | S-02 à S-08 (T-16) | 143, dont 37 ajoutés par T-16 | 143 | 0 | 4 / 0 (à arbitrer avec le PO) |
| Sprint 3 | S-09 à S-16, S-19, S-20 | *à renseigner* | *à renseigner* | *à renseigner* | *à renseigner* |

Consolidation à la date du dernier rapport (valeurs finales à mettre à jour avec le rapport du
sprint 3, T-18) :

| Indicateur | Valeur |
| --- | --- |
| Nombre total de tests | 215 sur toute la suite, relancée le 10/12/2026 ([`sprint-2.md`](../tests/sprint-2.md), section 6) |
| Tests réussis | 215 |
| Tests échoués | 0 |
| Bugs corrigés | 2 (B-01 et B-02 du sprint 1) ; les 4 comportements du sprint 2 restent ouverts ; sprint 3 *à renseigner* |
| Couverture mesurée | non mesurée (aucun outil de mesure installé) |
| Dette de test acceptée | voir ci-dessous |

Anomalies encore ouvertes, relevées au sprint 2 sans échec de test, faute de critère écrit qui les
tranche :

| # | Description | Gravité | Statut |
| --- | --- | --- | --- |
| B-01 | Une recette `VALIDEE` peut être modifiée et reste `VALIDEE`, sans nouvelle validation | *à renseigner* | ouverte |
| B-02 | Tout compte connecté, par exemple un intendant, peut créer, modifier et supprimer des recettes et des ingrédients, alors que S-03 parle du chef | *à renseigner* | ouverte |
| B-03 | Le même ingrédient peut figurer sur plusieurs lignes d'une recette | *à renseigner* | ouverte |
| B-04 | La fiche d'une recette sans aucune ligne répond 500 (cas obtenu seulement en créant la recette directement en base) | mineure | ouverte |

Dette de test assumée dans les rapports :

| Zone non couverte | Pourquoi |
| --- | --- |
| Rendu visuel des pages | Les tests vérifient les réponses et le contenu HTML, pas l'affichage ; couvert par la démo |
| Taux de couverture du code | Aucun outil de mesure installé |
| Modification et suppression d'un ingrédient sans session | Critère de S-01, hors du périmètre S-02 à S-06 |
| Rôle « administrateur » de S-05 | Absent des rôles du projet, à confirmer avec le PO |

Les tests manuels d'acceptation prévus dans les rapports (scénarios de démo au PO) n'ont pas de
résultat consigné : *à renseigner*.

## 10. Rétrospective globale

### Ce qui a fonctionné

- Le backlog initial a été structuré avec des epics, stories, priorités et estimations.
- Les règles Git et la Definition of Done ont été écrites avant l'accélération du développement.
- Le chemin critique métier a été identifié et a guidé le déplacement de S-03.
- GitHub Projects relie désormais les tâches, les statuts et les pull requests au dépôt.
- La stack retenue limite la configuration et permet de partager une base de code unique.

### Ce qui a posé problème

- Le projet a démarré tardivement et plusieurs séances n'ont pas produit de livrable.
- La capacité réelle n'a pas été mesurée assez tôt.
- Le premier engagement du sprint 1 dépassait la capacité disponible.
- Plusieurs tâches ont d'abord été créées sans responsable.
- Les comptes rendus, rapports de tests et heures réelles restent à tenir au fil des séances.

### Leçons retenues

1. Mesurer la capacité avant d'engager les stories permet d'éviter un sprint sans marge.
2. Découper les stories en tâches affectées rend les blocages visibles plus tôt.
3. Le chemin critique doit guider les priorités lorsque le temps est limité.
4. Les retours du PO, les heures et les résultats de tests doivent être consignés le jour même.
5. Une Definition of Done utile doit être appliquée au board, au code et à la documentation.

### Actions d'amélioration

| Action | Responsable | Échéance | Statut |
| --- | --- | --- | --- |
| Renseigner les heures réelles dans le board et les pages de sprint | *à confirmer* | *à renseigner* | à faire |
| Produire un rapport de tests pour chaque sprint | Youssef Essid | *à renseigner* | à faire |
| Consigner chaque démo et décision du PO dans un CR | *à confirmer* | à chaque sprint | en cours |
| Recalculer la vélocité avant chaque nouvel engagement | Scrum Master | chaque planning | à faire |

## 11. Perspectives

Les perspectives dépendent de la vélocité réellement obtenue et de la validation du PO.

Les fonctionnalités encore prévues au sprint 3 sont la composition des menus, le cycle de deux
semaines, le menu du jour, le coût, les allergènes et la nutrition d'un menu, son export PDF et les
notifications. Celles qui ne seraient pas terminées le 10/12 seront listées ici.

Les stories suivantes restent explicitement hors engagement à ce stade :

- S-21 — alerte de non-respect du cycle (`Could`) ;
- S-22 — API des menus pour un site externe (`Could`).

Si le projet continuait après la clôture, il faudrait également renforcer la couverture des rôles,
ajouter des migrations de base de données, automatiser davantage la vérification du workflow et
préparer l'API externe à partir d'un contrat versionné.

## Annexes

- Backlog : [`docs/backlog/`](../backlog/)
- UML : [`docs/uml/`](../uml/)
- Planning : [`docs/planning-gantt.md`](../planning-gantt.md)
- Sprints : [`docs/sprints/`](../sprints/)
- Comptes rendus : [`docs/reunions/`](../reunions/)
- Tests : [`docs/tests/`](../tests/)
- Workflow Git : [`CONTRIBUTING.md`](../../CONTRIBUTING.md)
