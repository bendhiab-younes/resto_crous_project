# Sprint 2 — Recettes, rôles, stock et validation — 09/11/2026

- **Objectif du sprint** : un chef crée une recette et la propose, l'intendant la valide ou la refuse
  selon le stock.
- **Scrum Master du sprint** : Younes Ben Dhiab
- **Capacité** : 4 × 3 h = **12 h**, plus les heures hors séance (non suivies)
- **Engagement** : 24 points

## 1. Stories engagées

| Story | Intitulé | Pts | Responsable | Statut en fin de sprint |
| --- | --- | --- | --- | --- |
| S-03 | Création d'une recette | 5 | Younes Ben Dhiab | terminée |
| S-04 | Nutrition, allergènes et coût d'une recette | 5 | Younes Ben Dhiab | terminée |
| S-05 | Gestion des rôles | 3 | Younes Ben Dhiab | terminée |
| S-06 | Proposition d'une recette à la validation | 3 | Younes Ben Dhiab | terminée |
| S-07 | Saisie du stock des ingrédients | 3 | Aziz Mdallel | terminée |
| S-08 | Validation ou refus d'une recette selon le stock | 5 | Younes Ben Dhiab | terminée |

**Total engagé : 24 pts — Total livré (vélocité) : 24 pts**

S-05, S-06 et S-08, prévues au sprint 3, ont été avancées au planning du 09/11 : S-03 était déjà
livrée et il restait peu de travail sur le contenu prévu. S-17 (export PDF d'une recette, 3 pts) et
S-18 (coût et allergènes pendant la validation, 2 pts) ont été livrées en plus, sans être
engagées : elles ont été présentées au PO avec le sprint 3 et validées le 10/12/2026.

## 2. Tâches

| Tâche | Story | Assigné | Est. (h) | Réel (h) | Statut |
| --- | --- | --- | --- | --- | --- |
| T-13 | S-03 | Younes Ben Dhiab | 1 | | fait |
| T-14 | S-03 | Younes Ben Dhiab | 1 | | fait |
| T-15 | S-03 | Adam Youssef--Muzzi | 1.5 | | fait |
| T-16 | S-02 à S-08 | Youssef Essid | 1 | | en cours |
| T-23 | S-04 | Youssef Essid | à estimer | | fait |
| T-24 | S-17 | Aziz Mdallel | à estimer | | fait |
| T-25 | S-05 | Younes Ben Dhiab | à estimer | | fait |
| T-26 | S-06 | Younes Ben Dhiab | à estimer | | fait |
| T-27 | S-08 | Younes Ben Dhiab | à estimer | | fait |
| T-28 | S-07 | Aziz Mdallel | à estimer | | fait |
| T-29 | S-08 | Younes Ben Dhiab | à estimer | | fait |
| T-30 | S-07 | Adam Youssef--Muzzi | à estimer | | fait |
| T-31 | S-08 | Adam Youssef--Muzzi | à estimer | | fait |

**Total estimé : non estimé (T-23 à T-31) — Total réel : non suivi — Écart : non mesurable**

Les tâches T-23 à T-31 ont été créées sans estimation en heures (« à fixer en équipe »).

## 3. Démo au PO

- Scénario démontré : présentation rapide de l'avancement, le 09/11/2026.
- Ce que le PO a validé : S-01 à S-08.
- Ce que le PO a demandé de changer : rien *(détail dans `docs/reunions/CR-S2-revue.md`)*.

## 4. Tests

Résultats détaillés : `docs/tests/sprint-2.md`.

| Indicateur | Valeur |
| --- | --- |
| Tests passants / total | 158 / 158 |
| Bugs trouvés | 4 comportements à arbitrer avec le PO (B-01 à B-04) |
| Bugs corrigés dans le sprint | 0 |

## 5. Bilan chiffré

| Indicateur | Planifié | Réalisé |
| --- | --- | --- |
| Points | 24 | 24 |
| Heures | non estimé | non suivi |
| Stories terminées | 6 | 6 |

Explication des écarts : les 24 points engagés sont livrés, plus 5 points hors engagement (S-17 et
S-18), parce que S-03 était terminée avant le planning et que les tâches en avance du sprint 1 (T-23,
T-24) étaient prêtes. Sans estimation en heures ni heures réelles, l'écart en heures n'est pas
mesurable.

## 6. Rétrospective

*Brouillon rédigé le 12/12/2026 à partir de l'historique du dépôt (PR, CR, rapports de tests), à valider par l'équipe.*

| Ce qui a bien marché | Ce qui a posé problème |
| --- | --- |
| 24 points sur 24, plus S-17 et S-18 livrées en avance | Tâches T-23 à T-31 créées sans estimation en heures |
| Quatre personnes en parallèle sur des branches indépendantes grâce aux contrats des issues | Un envoi direct sur `dev`, sans PR |
| S-01 à S-08 validées par le PO le 09/11, sans changement demandé | Quatre comportements sans critère écrit (B-01 à B-04), trouvés tard par les tests |
| 158 tests, tous passants | Un mois sans séance entre le 09/11 et le 10/12, donc sans retour du PO |
| | T-16 incomplète, reportée au sprint 3 |

**Actions pour le sprint suivant** (concrètes et vérifiables) :

| # | Action | Responsable | Vérifié au sprint suivant |
| --- | --- | --- | --- |
| 1 | Protéger `dev` par un ruleset : seul le Scrum Master la met à jour | Younes Ben Dhiab | ☑ |
| 2 | Préparer les issues du sprint 3 (contrat, `Blocked by`) avant la séance | Younes Ben Dhiab | ☑ (09/12) |
| 3 | Poser au PO les questions ouvertes du 09/11 | Younes Ben Dhiab | ☐ (non tranchées) |

## 7. Report au sprint suivant

| Story / tâche | Pourquoi non terminée | Décision |
| --- | --- | --- |
| T-16 | Comparaison de S-07 et S-08 aux critères non faite | replanifiée en sprint 3 |
