# Rapport final — Gestionnaire de menus et de recettes

> **État du document :** version finale de T-21, au 12/12/2026, avant la présentation du 14/12.
> Les heures réelles n'ont jamais été saisies : le rapport le dit plutôt que de les reconstituer.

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

Notion, prévu au cadrage, est devenu payant : l'équipe est passée à GitHub Projects le 06/11, en
une séance, sans perte de contenu (backlog repris en issues). Ce changement a aussi rapproché le
suivi du code : une issue, une branche, une PR et un test portent le même identifiant.

Le workflow retenu impose :

1. une branche par story ou tâche ;
2. un identifiant `S-xx` ou `T-xx` dans la branche, les commits et la pull request ;
3. une pull request vers `main` ;
4. une relecture et une approbation avant le merge ;
5. des tests nominaux et d'erreur pour chaque story livrée ;
6. la mise à jour de la documentation et du board à la clôture du sprint.

Deux règles sont imposées par GitHub plutôt que par convention : seul le Scrum Master peut merger
dans `main` (ruleset en place dès le début du développement), et lui seul met à jour `dev`
(ruleset ajouté au sprint 2, après un envoi direct sur `dev`).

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

Il comprend 22 stories, de S-01 à S-22, pour un total de 76 points : 68 points `Must` et `Should`,
8 points `Could`. Les stories Must portent le
parcours critique ingrédients → recettes → calculs → validation → menus. Les stories S-21 et S-22
restent au backlog avec la priorité `Could`.

Les exports détaillés sont disponibles dans [`docs/backlog/`](../backlog/), exportés du board le
12/12/2026. Le board GitHub Projects reste la source de vérité ; sa vue « Rendus » regroupe une
carte par livrable attendu, avec le lien vers le fichier du dépôt.

En fin de projet, 20 stories sur 22 sont terminées et validées par le PO : les 68 points `Must` et
`Should`. Seules S-21 et S-22 (`Could`) restent au backlog.

## 4. Modélisation

Les diagrammes Mermaid du projet décrivent :

- les acteurs et cas d'utilisation dans [`docs/uml/cas-usage.md`](../uml/cas-usage.md) ;
- les entités et relations dans [`docs/uml/classes.md`](../uml/classes.md) ;
- le workflow de validation dans [`docs/uml/sequence-validation.md`](../uml/sequence-validation.md).

Les choix structurants sont les suivants :

- les propriétés nutritionnelles, le coût et les allergènes d'une recette sont dérivés de ses
  lignes d'ingrédients, jamais saisis ;
- `LigneRecette` porte la quantité et relie une recette à un ingrédient ;
- `Stock` est séparé de `Ingredient` afin de conserver une simulation remplaçable ;
- le statut d'une recette suit le cycle `BROUILLON` → `A_VALIDER` → `VALIDEE` ou `REFUSEE` ;
- un `Menu` porte un jour unique et cinq `LigneMenu` : deux protéines, un féculent, un légume et un
  plat végétarien, chacune avec son emplacement ;
- la semaine du cycle (1 ou 2) est dérivée de la parité de la semaine ISO du jour, sans saisie ;
- une `Notification` est adressée à un utilisateur : à la création d'un menu dont le stock ne
  couvre pas les recettes, chaque intendant en reçoit une.

Les diagrammes ont été mis à jour au sprint 3 (T-40) pour les menus et les notifications ; ils
correspondent au code livré.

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
| 0 | 17/09, 05/10, 13/10 | Cadrage : dépôt, stack, outils de suivi, règles d'équipe | 0 |
| 1 | 06/11 | Connexion et ingrédients (S-01, S-02) | 10 |
| 2 | 09/11 | Recettes, rôles, stock et validation (S-03 à S-08) | 24 |
| 3 | 10/12 | Menus, notifications et livrables finaux (S-09 à S-16, S-19, S-20) | 29 |
| 4 | 14/12 | Présentation finale | 0 |

La capacité est calculée par la formule de [`docs/sprints/README.md`](../sprints/README.md) :
nombre de membres présents × (durée de la séance + heures hors séance).

| Élément | Valeur |
| --- | --- |
| Capacité totale réellement disponible | 6 séances de 3 h à 4 personnes, soit 72 h en séance : 36 h au sprint 0 (3 séances), 12 h à chacun des sprints 1 à 3. Du travail a eu lieu hors séance, notamment le 08/11, le 07/12 et le 09/12 (historique git), sans suivi des heures : au moins 8 h estimées au total, voir « Budget et coûts » |
| Date réelle de fin | Développement terminé le 10/12/2026 comme prévu (dernier merge : PR #100), présentation le 14/12/2026 |
| Vélocité par sprint | Sprint 1 : 10 points. Sprint 2 : 24 points, plus 5 hors engagement. Sprint 3 : 29 points |
| Écart entre planning prévu et planning réel | Voir ci-dessous |

Écarts constatés entre le planning et le déroulement :

- **Sprint 1** : le plan d'origine (12,5 h de tâches pour 12 h de capacité) dépassait la capacité.
  S-03 et les tâches T-13 à T-16 ont été reportées au sprint 2
  ([`sprint-1.md`](../sprints/sprint-1.md)).
- **Sprint 2** : prévu à 13 points (S-03, S-04, S-07), l'engagement a été porté à 24 points le
  09/11 en avançant S-05, S-06 et S-08 ; S-17 et S-18 ont été livrées en plus, sans être engagées
  ([`sprint-2.md`](../sprints/sprint-2.md)). T-16 a été replanifiée au sprint 3.
- **Sprint 3** : décision du 09/12 de placer tout le reste du backlog `Must` et `Should` dans un
  seul sprint, la séance du 14/12 étant réservée à la présentation. En cas de manque de temps, S-20
  puis S-14 passent dans les perspectives ; S-21 et S-22 (`Could`) restent au backlog
  ([`sprint-3.md`](../sprints/sprint-3.md)).
- **Sprint 3** réalisé : les 29 points engagés sont livrés le 10/12, le repli prévu n'a pas servi.
- L'écart en heures entre l'estimé et le réel ne peut pas être calculé : les heures réelles n'ont
  été saisies ni sur le board, ni dans les pages de sprint. C'est la principale faiblesse du suivi
  (section 10).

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
| Heures réelles | non suivies (36 h de séance) |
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
| Heures estimées / réelles | 8,5 h / non suivies |
| Tests exécutés et passants | 39 sur 39 pour le périmètre du sprint, plus 35 tests en avance sur S-03 et S-04, soit 74 au total ([`docs/tests/sprint-1.md`](../tests/sprint-1.md)) |
| Anomalies | 2 trouvées, 2 corrigées dans le sprint (B-01 majeure, B-02 mineure) |
| Retours du PO | validées le 09/11/2026 ([`CR-S2-revue.md`](../reunions/CR-S2-revue.md)) |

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
| Heures estimées / réelles | non estimées (T-23 à T-31 créées sans estimation) / non suivies |
| Tests exécutés et passants | 158 sur 158 selon la page de sprint ([`sprint-2.md`](../sprints/sprint-2.md)) ; le rapport de tests, complété par T-16, compte 143 cas sur 143 pour le périmètre S-02 à S-08 et 215 tests réussis sur toute la suite relancée le 10/12/2026 ([`docs/tests/sprint-2.md`](../tests/sprint-2.md)) |
| Anomalies | 4 comportements relevés (B-01 à B-04), 0 corrigé dans le sprint ; B-04 corrigée au sprint 3 |
| Retours du PO | validées le 09/11/2026 |

Quatre comportements ont été relevés sans critère écrit pour les trancher (B-01 à B-04 du rapport
de tests), ainsi que la question du rôle « administrateur » de S-05. B-04 a été corrigée au
sprint 3 ; les autres sont acceptées en l'état (section 9). La comparaison de S-07 et S-08 à leurs critères (T-16) a été
replanifiée au sprint 3.

### Sprint 3 — Menus, notifications et livrables finaux

Dernier sprint de développement, le 10/12/2026 : la séance du 14/12 est réservée à la présentation.
L'objectif est que l'intendant compose les menus d'un cycle de deux semaines à partir des recettes
validées, que les usagers consultent le menu du jour et que tous les livrables soient prêts
([`docs/sprints/sprint-3.md`](../sprints/sprint-3.md)).

Engagement : 29 points sur 10 stories, pour une capacité de 12 h en séance plus les heures hors
séance des 07/12 et 09/12 (non suivies) :

| Responsable | Stories | Points |
| --- | --- | ---: |
| Younes Ben Dhiab | S-09, S-10, S-11, S-12 | 13 |
| Youssef Essid | S-13, S-15, S-19 | 7 |
| Aziz Mdallel | S-14, S-16, S-20 | 9 |

T-34 (calculs d'un menu, S-13, S-15, S-19) a été reprise par Younes Ben Dhiab le 10/12 pour
débloquer T-35. Adam Youssef--Muzzi a fait les pages des menus (T-39) et les diagrammes (T-40),
Youssef Essid les tests de S-07 et S-08 (T-16), le rapport de tests (T-18) et la correction de B-04.

Décisions de planification du 09/12 :

- le cycle de deux semaines est déduit de la parité de la semaine ISO du jour du menu, sans saisie
  supplémentaire ;
- la nutrition d'un menu (S-19) est la moyenne des valeurs pour 100 g de ses cinq recettes ;
- les questions ouvertes au PO, restées sans réponse le 09/11, conservent le comportement actuel.

| Élément | Résultat |
| --- | --- |
| Stories terminées au sens de la Definition of Done | 10 sur 10 (S-09 à S-16, S-19, S-20), heures réelles exceptées |
| Vélocité | 29 points |
| Heures estimées / réelles | 13,5 h pour les tâches estimées (T-32 à T-40 non estimées) / non suivies |
| Tests exécutés et passants | 73 cas sur 73 pour S-09 à S-20 ; 237 sur 237 sur toute la suite ([`docs/tests/sprint-3.md`](../tests/sprint-3.md)) |
| Anomalies | aucune nouvelle ; B-04 du sprint 2 corrigée, avec un test qui reproduit l'erreur |
| Retours du PO | validées le 10/12/2026, ainsi que S-17 et S-18 ([`CR-S3-revue.md`](../reunions/CR-S3-revue.md)) |

## 7. Suivi quantitatif

Les valeurs planifiées proviennent du planning révisé le 06/11 ([`docs/sprints/README.md`](../sprints/README.md)).
Les valeurs réalisées viennent du board et des pages de sprint.

| Sprint | Points planifiés | Points réalisés | Heures planifiées | Heures réelles | Vélocité |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 5 | non suivies | — |
| 1 | 10 | 10 | 8.5 | non suivies | 10 |
| 2 | 24 | 29 (dont 5 hors engagement) | non estimées | non suivies | 24 |
| 3 | 29 | 29 | 13,5 (tâches estimées) | non suivies | 29 |
| 4 | 0 | — | — | — | — |
| **Total** | **63** | **68** | — | — | — |

Le sprint 2 était prévu à 13 points au planning du 06/11 ; l'équipe l'a porté à 24 points au
planning du 09/11. Le sprint 4 (14/12) est réservé à la présentation finale.

Les sprints 1 à 3 engagent 63 points au total. S-17 (3 points) et S-18 (2 points), livrées au
sprint 2 sans y être engagées, ne figurent dans l'engagement d'aucun sprint ; S-21 et S-22
(`Could`) restent au backlog.

Autres indicateurs issus des pages de sprint :

| Sprint | Stories engagées | Stories terminées | Tâches reportées |
| --- | ---: | ---: | --- |
| 0 | 0 (4 tâches) | 4 tâches sur 4 | aucune |
| 1 | 2 | 2 | S-03, T-13 à T-16 (sorties au planning) |
| 2 | 6 | 6 | T-16 |
| 3 | 10 | 10 | aucune |

La vélocité est passée de 10 à 24 puis 29 points par séance. Deux raisons, visibles dans les pages
de sprint : les tâches en avance de phase (T-23, T-24) et la préparation des issues avant la séance
(09/12). Les heures réelles n'ayant pas été saisies, le rapport entre charge et capacité ne peut
pas être calculé ; seule la capacité en séance est mesurée.

Le planning initial de l'export [`docs/backlog/sprints.csv`](../backlog/sprints.csv) prévoyait
15, 19, 20 et 14 points pour les sprints 1 à 4, puis un sprint 5 de clôture. Il supposait une
séance par semaine ; le calendrier réel n'en comptait que trois après le cadrage. Le planning
révisé le 06/11 a donc réparti les mêmes stories sur trois sprints, en gardant le périmètre complet
et en plaçant S-21 et S-22 (`Could`) en variable d'ajustement.

### Budget et coûts

Le TP ne fixe pas de budget en euros. Pour donner un ordre de grandeur, le temps de l'équipe est
valorisé au SMIC horaire brut de 2026, **12,02 € de l'heure (hypothèse)**.

| Poste | Base | Montant |
| --- | --- | ---: |
| Développement et gestion de projet en séance | 6 séances × 3 h × 4 personnes = 72 h | 865,44 € |
| Présentation finale du 14/12 (la séance elle-même) | non comptée | non chiffré |
| Travail hors séance, estimation plancher (voir ci-dessous) | 8 h : Younes 4 h, Adam 2 h, Youssef 1 h, Aziz 1 h | 96,16 € |
| Suivi et code : GitHub (dépôt, Issues, Projects, rulesets) | offre gratuite | 0 € |
| Notion | abandonné le 06/11, devenu payant | 0 € |
| Assistants de code : GitHub Copilot (GitHub Student Developer Pack) et OpenCode | offre étudiante, outil open source | 0 € |
| Assistant de code : Claude (Claude Code) | outil d'IA utilisé par l'équipe, coût non chiffré | non chiffré |
| Stack : Python, FastAPI, SQLAlchemy, SQLite, Jinja2, pytest, reportlab | logiciels libres | 0 € |
| Hébergement | application exécutée en local | 0 € |
| **Total** | 72 h en séance et 8 h hors séance, soit 80 h | **961,60 €** |

Les 68 points livrés reviennent à environ 14,14 € par point (961,60 € pour 68 points), dont
12,73 € pour les seules heures en séance.

**Les 8 heures hors séance sont une estimation plancher, non mesurée.** Du travail a eu lieu hors
séance, notamment le 08/11, le 07/12 et le 09/12, puis pour les derniers documents du 12/12 au
14/12. Les heures n'ont jamais été saisies : le chiffre vient de l'historique du dépôt (commits,
pull requests, issues et commentaires datés, regroupés en plages d'activité, arrondies à la demi-heure
avec un minimum d'une demi-heure par jour et par personne). Les horaires d'envoi ne donnent pas la durée
réelle du travail : la réflexion, les essais en local et la préparation de la démo sans envoi
n'y figurent pas. Le coût réel est donc plus élevé que 961,60 €. Le choix d'outils gratuits est
délibéré ; il a été mis à l'épreuve quand Notion est devenu payant.

### Utilisation de l'IA

Le PO a autorisé les outils d'IA pour coder (décision 11 de [`CR-S1-planning.md`](../reunions/CR-S1-planning.md)).
L'équipe a utilisé GitHub Copilot, OpenCode et Claude (Claude Code) pour le code, les tests, la
documentation et la présentation. Les règles de l'équipe : l'auteur d'une PR doit savoir expliquer son
code, les résultats attendus des tests de calcul sont vérifiés à la main, et les décisions
(périmètre, validations du PO, arbitrages) restent celles de l'équipe et du PO.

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

Les calculs métier (coût, nutrition, allergènes, ingrédients manquants, calculs d'un menu) sont
regroupés dans [`app/calculs.py`](../../app/calculs.py), sans dépendance à la base : ils sont
testés directement. Les exports PDF utilisent reportlab ([`app/pdf.py`](../../app/pdf.py)), les
notifications sont créées par [`app/notifications.py`](../../app/notifications.py), et l'accès par
rôle est contrôlé par la dépendance `exiger_role` de [`app/auth.py`](../../app/auth.py).

Principales difficultés techniques et leur traitement :

| Difficulté | Traitement |
| --- | --- |
| Sessions serveur, protection des pages, saisie perdue après une erreur | Session en base, dépendances `exiger_connexion` et `exiger_role`, formulaire réaffiché avec la saisie (contrat complété après B-01 du sprint 1) |
| SQLite n'applique pas les clés étrangères par défaut | Activation à chaque connexion ; suppression d'une recette utilisée dans un menu refusée (409) |
| Pas d'outil de migration | Base recréée après chaque changement de modèle, consigne écrite dans `CLAUDE.md` et le guide de démarrage |
| Travail en parallèle sur des fichiers communs | Contrat dans chaque issue ; un seul conflit (PR #92 et #93, même import), résolu en gardant les deux |
| Fiche d'une recette sans ingrédient en erreur 500 (B-04) | Test qui reproduit l'erreur, puis correction (PR #99) |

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
| [Sprint 3](../tests/sprint-3.md) | S-09 à S-20 (T-18) | 73 | 73 | 0 | 0 nouvelle / 1 (B-04 du sprint 2) |

Consolidation en fin de projet :

| Indicateur | Valeur |
| --- | --- |
| Nombre total de tests | 237 sur toute la suite, sur `main` au commit `ae4de3a` ; 238 après la PR #102 (TC-S03-20, libellés des listes) |
| Tests réussis | 237 |
| Tests échoués | 0 |
| Bugs corrigés | 3 : B-01 et B-02 du rapport du sprint 1, B-04 du rapport du sprint 2 (chaque rapport numérote ses anomalies à partir de B-01) ; B-01 à B-03 du rapport du sprint 2 acceptés en l'état |
| Couverture mesurée | non mesurée (aucun outil de mesure installé) |
| Dette de test acceptée | voir ci-dessous |

Anomalies du sprint 2, relevées sans échec de test faute de critère écrit qui les tranche. Les
questions posées au PO le 09/11 n'ont pas été tranchées ; l'équipe garde le comportement actuel :

| # | Description | Gravité | Statut |
| --- | --- | --- | --- |
| B-01 | Une recette `VALIDEE` peut être modifiée et reste `VALIDEE`, sans nouvelle validation | majeure | acceptée en l'état, en perspective |
| B-02 | Tout compte connecté, par exemple un intendant, peut créer, modifier et supprimer des recettes et des ingrédients, alors que S-03 parle du chef | majeure | acceptée en l'état, en perspective |
| B-03 | Le même ingrédient peut figurer sur plusieurs lignes d'une recette | mineure | acceptée : les calculs additionnent les quantités |
| B-04 | La fiche d'une recette sans aucune ligne répond 500 (cas obtenu seulement en créant la recette directement en base) | mineure | corrigée le 10/12/2026 (PR #99) |

Dette de test assumée dans les rapports :

| Zone non couverte | Pourquoi |
| --- | --- |
| Rendu visuel des pages | Les tests vérifient les réponses et le contenu HTML, pas l'affichage ; couvert par la démo |
| Taux de couverture du code | Aucun outil de mesure installé |
| Modification et suppression d'un ingrédient sans session | Critère de S-01, hors du périmètre S-02 à S-06 |
| Rôle « administrateur » de S-05 | Absent des rôles du projet ; question au PO non tranchée |

Tests manuels d'acceptation : les présentations au PO du 09/11 et du 10/12 ont validé S-01 à S-20 ([`docs/reunions/`](../reunions/)). Les 12 étapes du scénario de la démo
finale ont été vérifiées sur l'application le 10/12 ([`scenario-demo.md`](scenario-demo.md)).

## 10. Rétrospective globale

### Ce qui a fonctionné

- Le backlog complet (8 epics, 22 stories estimées) était prêt dès le cadrage, et le chemin
  critique a guidé chaque arbitrage de planning.
- Le passage de Notion à GitHub Projects s'est fait en une séance, et a relié le suivi au code.
- Les contrats écrits dans les issues ont permis à quatre personnes de travailler en parallèle sur
  des branches indépendantes.
- La traçabilité est complète : chaque story se suit de l'issue à la branche, aux commits, à la PR
  et aux cas de test `TC-Sxx-yy`.
- Les règles importantes sont imposées par GitHub (rulesets sur `main` et `dev`), pas seulement
  écrites.
- La vélocité a augmenté à chaque sprint (10, 24, 29 points) ; toutes les stories `Must` et
  `Should` sont livrées et validées par le PO.

### Ce qui a posé problème

- Trois séances sans livrable au départ, et un mois sans séance entre le 09/11 et le 10/12.
- Les heures réelles n'ont jamais été saisies : la vélocité en heures et la qualité des estimations
  ne sont pas mesurables.
- Plusieurs tâches ont été créées sans estimation en heures (T-23 à T-40).
- Des comportements sans critère écrit (B-01 à B-03) ont été trouvés tard, et les questions au PO
  sont restées sans réponse.
- Le sprint 3 dépendait d'une chaîne de tâches (T-32, puis T-33 et T-35) : une tâche en retard
  bloquait les suivantes.
- Les rétrospectives et une partie des livrables ont été concentrées en fin de projet.

### Leçons retenues

1. Saisir les heures à la fin de chaque tâche : sans ce chiffre, on ne peut ni vérifier une
   estimation, ni défendre un planning.
2. Écrire le contrat d'une tâche avant de l'affecter : c'est ce qui rend le travail parallèle
   possible.
3. Une règle d'équipe tient quand l'outil l'impose (rulesets), pas quand elle est seulement écrite.
4. Préparer le sprint avant la séance : le sprint 3 a livré 29 points en une séance parce que ses
   issues étaient prêtes la veille.
5. Poser les questions au PO dès qu'un critère manque, et noter la réponse dans un CR le jour même.

### Ce qu'on ferait autrement

- Faire la rétrospective en fin de chaque séance, même en 10 minutes.
- Mettre une estimation en heures sur chaque tâche au planning, et le réel sur le board avant de
  passer la carte à « Terminé ».
- Écrire les critères d'acceptation des rôles et du workflow (qui peut modifier quoi) dès le
  cadrage.

### Actions d'amélioration

| Action | Responsable | Échéance | Statut |
| --- | --- | --- | --- |
| Renseigner les heures réelles dans le board et les pages de sprint | chacun | chaque tâche | non tenue : retenue comme leçon |
| Produire un rapport de tests pour chaque sprint | Youssef Essid | chaque sprint | faite (sprints 1 à 3) |
| Consigner chaque démo et décision du PO dans un CR | Younes Ben Dhiab | à chaque sprint | faite (CR du 06/11, du 09/11 et du 10/12) |
| Recalculer la vélocité avant chaque nouvel engagement | Scrum Master | chaque planning | faite (10, puis 24, puis 29 points) |

## 11. Perspectives

Toutes les stories `Must` et `Should` sont livrées. Si le projet continuait, le sprint suivant
porterait sur :

- **Fonctionnalités restées au backlog** : S-21, alerte de non-respect du cycle (`Could`, 3 points),
  et S-22, API des menus pour un site externe (`Could`, 5 points), à partir d'un contrat versionné.
- **Règles métier à trancher avec le PO** : modification d'une recette déjà validée (B-01), droits
  de création des recettes et des ingrédients (B-02), ingrédient en double dans une recette
  (B-03), rôle « administrateur » de S-05, et nouvelle proposition d'une recette refusée.
- **Technique** : un outil de migration de base de données, la mesure de la couverture des tests,
  et un déploiement sur un serveur plutôt qu'une exécution en local.
- **Process** : heures réelles saisies à chaque tâche et rétrospective à chaque séance.

## Annexes

- Backlog : [`docs/backlog/`](../backlog/)
- UML : [`docs/uml/`](../uml/)
- Planning : [`docs/planning-gantt.md`](../planning-gantt.md)
- Sprints : [`docs/sprints/`](../sprints/)
- Comptes rendus : [`docs/reunions/`](../reunions/)
- Rapports de tests : [`docs/tests/`](../tests/)
- Scénario de la démo finale : [`scenario-demo.md`](scenario-demo.md)
- Tests : [`docs/tests/`](../tests/)
- Workflow Git : [`CONTRIBUTING.md`](../../CONTRIBUTING.md)
