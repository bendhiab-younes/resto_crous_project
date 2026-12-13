# Scénario de la démo finale (T-19)

Démo de bout en bout pour la présentation du 14/12/2026, 4 minutes sur les 10 de la présentation.
L'étape 7 est sautée si le temps manque. Répartition : Adam Youssef--Muzzi (étapes 1 à 4), Youssef
Essid (5 et 6), Younes Ben Dhiab (8, 9 et 12), Aziz Mdallel (10 et 11). Les 12 étapes ont été
vérifiées sur l'application le 10/12 et rejouées le 13/12/2026 (résultats dans `docs/tests/sprint-3.md`) ; la répétition en équipe reste à faire.

## Préparation

- Base de démo séparée, pour ne pas toucher à la base de travail : lancer les commandes avec
  `DATABASE_URL=sqlite:///demo.db`. Y créer les comptes `chef` (`CHEF`) et `intendant`
  (`INTENDANT`) avec `python -m app.creer_utilisateur`.
- Une recette validée par plat : 2 protéines, 1 féculent, 1 légume, 1 végétarien. Les 5 contiennent
  20 g d'huile d'olive, avec 60 g en stock : chaque recette passe seule la validation, mais le menu
  complet (100 g) déclenche la notification de l'étape 11.
- Une recette « Crêpes » en brouillon (farine, lait, œufs), avec les œufs à 0 en stock.
- Aucun menu à la date de la démo : il est composé à l'étape 8.
- Garder une copie de la base prête (`cp demo.db demo-pret.db`), puis lancer
  `DATABASE_URL=sqlite:///demo.db uvicorn app.main:app`.

## Déroulé

| # | Compte | Action | Ce qu'on montre | Story |
| --- | --- | --- | --- | --- |
| 1 | aucun | Ouvrir `/ingredients` | Pas d'accès sans session | S-01 |
| 2 | chef | Se connecter, créer un ingrédient avec un coût négatif, puis corriger | Validation des saisies | S-01, S-02 |
| 3 | chef | Ouvrir la fiche « Crêpes » | Coût, nutrition et allergènes calculés | S-03, S-04 |
| 4 | chef | Proposer la recette | Statut « à valider » | S-06 |
| 5 | intendant | Ouvrir Validations, puis Crêpes | Ingrédient manquant, validation impossible | S-07, S-08, S-18 |
| 6 | intendant | Dans Stock, mettre 2000 g d'œufs, puis valider | Validation selon le stock | S-07, S-08 |
| 7 | chef | Télécharger le PDF de la recette | Recette imprimable | S-17 |
| 8 | intendant | Composer le menu **à la date du jour** | 2 protéines, 1 féculent, 1 légume, 1 végétarien, recettes validées uniquement | S-09, S-10, S-11 |
| 9 | intendant | Ouvrir le menu | Coût, allergènes et nutrition approximative | S-13, S-15, S-19 |
| 10 | intendant | Télécharger le PDF du menu | Menu à afficher | S-16 |
| 11 | intendant | Ouvrir les notifications | Ingrédient manquant pour un menu | S-14, S-20 |
| 12 | aucun | Se déconnecter, ouvrir le menu du jour | Consultation sans compte | S-12 |

## Si quelque chose casse

Restaurer la base préparée (`cp demo-pret.db demo.db`), relancer l'application, et reprendre à l'étape
en cours. Ne pas improviser de nouvelles données pendant la démo.
