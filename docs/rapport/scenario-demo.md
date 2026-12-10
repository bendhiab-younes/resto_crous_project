# Scénario de la démo finale (T-19)

Démo de bout en bout pour la présentation du 17/12/2026, environ 8 minutes. Brouillon : les étapes
des menus et des notifications sont à confirmer une fois le sprint 3 terminé, et le scénario est
répété au moins une fois le 10/12.

## Préparation

- Base neuve : supprimer `resto.db`, puis créer les comptes `chef` (`CHEF`) et `intendant`
  (`INTENDANT`) avec `python -m app.creer_utilisateur`.
- Données : quelques ingrédients avec allergènes, une recette validée de chaque type (2 protéines,
  1 féculent, 1 légume, 1 végétarien) pour composer un menu, et une recette « Crêpes » en brouillon
  dont un ingrédient manque en stock.
- Sauvegarder la base prête (`cp resto.db demo.db`) pour pouvoir la restaurer après une répétition.

## Déroulé

| # | Compte | Action | Ce qu'on montre | Story |
| --- | --- | --- | --- | --- |
| 1 | aucun | Ouvrir `/ingredients` | Pas d'accès sans session | S-01 |
| 2 | chef | Se connecter, créer un ingrédient, essayer un coût négatif | Validation des saisies | S-01, S-02 |
| 3 | chef | Ouvrir la fiche « Crêpes » | Coût, nutrition et allergènes calculés | S-03, S-04 |
| 4 | chef | Proposer la recette | Statut « à valider » | S-06 |
| 5 | intendant | Ouvrir Validations, puis Crêpes | Ingrédient manquant, validation impossible | S-07, S-08, S-18 |
| 6 | intendant | Compléter le stock, valider | Validation selon le stock | S-07, S-08 |
| 7 | chef | Télécharger le PDF de la recette | Recette imprimable | S-17 |
| 8 | intendant | Composer le menu d'un jour | 2 protéines, 1 féculent, 1 légume, 1 végétarien, recettes validées uniquement | S-09, S-10, S-11 |
| 9 | intendant | Ouvrir le menu | Coût, allergènes et nutrition approximative | S-13, S-15, S-19 |
| 10 | intendant | Télécharger le PDF du menu | Menu à afficher | S-16 |
| 11 | intendant | Ouvrir les notifications | Ingrédient manquant pour un menu | S-14, S-20 |
| 12 | aucun | Se déconnecter, ouvrir le menu du jour | Consultation sans compte | S-12 |

## Si quelque chose casse

Restaurer la base préparée (`cp demo.db resto.db`), relancer l'application, et reprendre à l'étape
en cours. Ne pas improviser de nouvelles données pendant la démo.
