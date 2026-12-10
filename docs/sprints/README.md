# Suivi des sprints

Une séance de TP = un sprint. Chaque sprint a sa page : objectif, stories engagées, tâches avec
estimation et heures réelles, démo, tests, bilan chiffré et rétrospective.

| Sprint | Séance | Page | Objectif | Pts planifiés | Capacité (h) | Vélocité |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 17/09 → 06/11 | [sprint-0.md](sprint-0.md) | Cadrage : dépôt, stack, outils de suivi, règles d'équipe | 0 | non renseignée | — |
| 1 | 06/11 | [sprint-1.md](sprint-1.md) | Connexion et ingrédients (S-01, S-02) | 10 | 12 + hors séance | 10 |
| 2 | 09/11 | [sprint-2.md](sprint-2.md) | Recettes, rôles, stock et validation (S-03 à S-08) | 24 | 12 + hors séance | 24 |
| 3 | 10/12 | [sprint-3.md](sprint-3.md) | Menus, notifications et livrables finaux (S-09 à S-16, S-19, S-20) | 29 | 12 + hors séance | |
| 4 | 17/12 | — | Présentation finale | 0 | — | — |

Le sprint 2 a avancé S-05, S-06 et S-08, et livré en plus S-17 et S-18. Le sprint 3 reprend toutes les
stories restantes, sauf S-21 et S-22 (`Could`), qui restent au backlog. Détail
du calendrier : [`../planning-gantt.md`](../planning-gantt.md).

Nouveau sprint : copier [`TEMPLATE-sprint.md`](TEMPLATE-sprint.md) en `sprint-N.md` et le remplir
**pendant** la séance, pas après.

## Capacité : comment la calculer

```
capacité (h) = nb de membres présents × (durée de la séance + heures prévues hors séance)
```

Exemple pour une séance de 3 h et 4 membres sans travail hors séance : 4 × 3 = **12 h**.
Sans cette valeur, on ne peut pas comparer la charge planifiée à ce que l'équipe peut absorber —
c'est elle qui justifie d'engager plus ou moins de stories au sprint suivant.

## Vélocité

Vélocité = somme des points des stories **terminées au sens de la
[Definition of Done](../definition-of-done.md)** à la clôture du sprint. Une story à 90 % compte
pour 0 point. La vélocité des sprints passés sert de base à l'engagement du sprint suivant.
