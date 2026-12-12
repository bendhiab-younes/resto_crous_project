# Rapport de tests — Sprint 1 — 09/11/2026

- **Périmètre testé** : stories S-01, S-02 et tâche T-22
- **Responsable des tests** : Younes Ben Dhiab
- **Environnement** : Python 3.12.16, SQLite, `pytest 9.2.0`, macOS, commit `83c1099` de `main`
- **Commande** : `pytest -v`

## 1. Synthèse

| Indicateur | Valeur |
| --- | --- |
| Cas de test exécutés | 39 (S-01 : 14, S-02 : 19, T-22 : 6) |
| Réussis | 39 |
| Échoués | 0 |
| Non exécutés (bloqués) | 0 |
| Couverture (si mesurée) | non mesurée |

Verdict : *le périmètre du sprint est validé pour les tests automatisés*, parce que les 39 cas passent,
avec au moins un cas nominal et un cas d'erreur par story. La validation fonctionnelle dépend de la
démo au PO (section 4).

La même exécution couvre aussi 35 tests en avance sur le sprint 2, tous réussis : S-03 (25) et
S-04 (10). Ils sont détaillés en section 6, soit 74 tests au total.

## 2. Cas de test

| ID | Story | Niveau | Cas testé | Résultat attendu | Résultat obtenu | Statut |
| --- | --- | --- | --- | --- | --- | --- |
| TC-T22-01 | T-22 | unitaire | Clés étrangères SQLite | `PRAGMA foreign_keys` vaut 1 | Conforme | ✅ |
| TC-T22-02 | T-22 | unitaire | `init_db` crée les tables déclarées | Table présente en base | Conforme | ✅ |
| TC-T22-03 | T-22 | API | Page d'accueil | 200, HTML, titre affiché | Conforme | ✅ |
| TC-T22-04 | T-22 | API | Feuille de style | Référencée par la page et servie (200) | Conforme | ✅ |
| TC-T22-05 | T-22 | API | Route `/sante` | 200, `{"statut": "ok"}` | Conforme | ✅ |
| TC-T22-06 | T-22 | API (cas d'erreur) | Route inconnue | 404 | Conforme | ✅ |
| TC-S01-01 | S-01 | unitaire | Stockage du mot de passe | Le mot de passe n'apparaît pas dans le hash | Conforme | ✅ |
| TC-S01-02 | S-01 | unitaire | Vérification du mot de passe | Vrai si correct, faux sinon | Conforme | ✅ |
| TC-S01-03 | S-01 | unitaire | Salage | Deux hachages du même mot de passe diffèrent | Conforme | ✅ |
| TC-S01-04 | S-01 | unitaire (cas d'erreur) | Identifiant déjà pris | `IntegrityError` | Conforme | ✅ |
| TC-S01-05 | S-01 | API | Page de connexion | 200 | Conforme | ✅ |
| TC-S01-06 | S-01 | API | Connexion valide | 303 vers `/`, cookie posé, session en base | Conforme | ✅ |
| TC-S01-07 | S-01 | API | Cookie de session | Attribut `HttpOnly` | Conforme | ✅ |
| TC-S01-08 | S-01 | API (cas d'erreur) | Mauvais mot de passe | 401, message d'erreur, pas de cookie | Conforme | ✅ |
| TC-S01-09 | S-01 | API (cas d'erreur) | Compte inconnu | Réponse identique à un mauvais mot de passe | Conforme | ✅ |
| TC-S01-10 | S-01 | API (cas d'erreur) | Page protégée sans session | 303 vers `/connexion` | Conforme | ✅ |
| TC-S01-11 | S-01 | API (cas d'erreur) | Jeton de session inventé | 303 | Conforme | ✅ |
| TC-S01-12 | S-01 | API | Page protégée une fois connecté | 200 | Conforme | ✅ |
| TC-S01-13 | S-01 | API | Déconnexion | 303 vers `/connexion`, cookie effacé | Conforme | ✅ |
| TC-S01-14 | S-01 | API (cas d'erreur) | Réutilisation d'un cookie copié après déconnexion | 303, session supprimée en base | Conforme | ✅ |
| TC-S02-01 | S-02 | API | Création d'un ingrédient | 303, champs et allergènes enregistrés | Conforme | ✅ |
| TC-S02-02 | S-02 | API (cas d'erreur) | Nom vide | 422, message affiché, rien en base | Conforme | ✅ |
| TC-S02-03 | S-02 | API (cas d'erreur) | Coût négatif | 422, message affiché, rien en base | Conforme | ✅ |
| TC-S02-04 | S-02 | API (cas d'erreur) | Nom déjà pris (casse et espaces ignorés) | 422, message affiché, pas de doublon | Conforme | ✅ |
| TC-S02-05 | S-02 | API (cas d'erreur) | Valeur non numérique | 422 en HTML, message affiché | Conforme | ✅ |
| TC-S02-06 | S-02 | API (cas d'erreur) | `nan` et `inf` | 422, rien en base | Conforme | ✅ |
| TC-S02-07 | S-02 | API | Virgule décimale | `2,5` enregistré comme 2.5 | Conforme | ✅ |
| TC-S02-08 | S-02 | API (cas d'erreur) | Allergène inconnu | 422, rien en base | Conforme | ✅ |
| TC-S02-09 | S-02 | API (cas d'erreur) | Saisie après une erreur | Valeurs saisies réaffichées | Conforme | ✅ |
| TC-S02-10 | S-02 | API | Liste des ingrédients | 200, nom et allergènes affichés | Conforme | ✅ |
| TC-S02-11 | S-02 | API | Formulaire de création | 200, allergènes proposés | Conforme | ✅ |
| TC-S02-12 | S-02 | API | Formulaire de modification | 200, valeurs préremplies | Conforme | ✅ |
| TC-S02-13 | S-02 | API | Modification | 303, champs et allergènes remplacés | Conforme | ✅ |
| TC-S02-14 | S-02 | API | Modification sans changer le nom | 303 | Conforme | ✅ |
| TC-S02-15 | S-02 | API (cas d'erreur) | Modification vers un nom pris | 422, nom inchangé | Conforme | ✅ |
| TC-S02-16 | S-02 | API | Suppression | 303, ingrédient supprimé | Conforme | ✅ |
| TC-S02-17 | S-02 | API (cas d'erreur) | Ingrédient inexistant | 404 en lecture, modification et suppression | Conforme | ✅ |
| TC-S02-18 | S-02 | API (cas d'erreur) | Écriture sans session | 303, rien en base | Conforme | ✅ |
| TC-S02-19 | S-02 | unitaire | Chargement des allergènes répété | 14 allergènes, sans doublon | Conforme | ✅ |

## 3. Anomalies relevées

| # | Cas de test | Description | Gravité | Décision | Statut |
| --- | --- | --- | --- | --- | --- |
| B-01 | TC-S02-09 | Le contrat de T-12 ne prévoyait ni la variable `saisie`, ni le bouton de suppression, ni la variable `erreur` de la liste : une page conforme au contrat perdait la saisie après une erreur et ne permettait pas de supprimer | majeure | corrigée dans le sprint (contrat de T-12 et T-15 complété) | corrigée |
| B-02 | aucun (visuel) | En-tête du tableau des ingrédients moins large que le tableau | mineure | corrigée dans le sprint | corrigée |

*Gravité* — **bloquante** : empêche d'utiliser la fonctionnalité · **majeure** : résultat faux ou
contournement nécessaire · **mineure** : gêne sans conséquence fonctionnelle.

## 4. Tests manuels d'acceptation (démo PO)

| Étape du scénario | Attendu | Observé | OK |
| --- | --- | --- | --- |
| 1. Ouvrir `/ingredients` sans être connecté | Redirection vers la page de connexion | | ☐ |
| 2. Se connecter avec un mauvais mot de passe | Message d'erreur, sans indiquer si le compte existe | | ☐ |
| 3. Se connecter avec le bon mot de passe | Accès à l'application | | ☐ |
| 4. Créer 3 ingrédients avec allergènes, nutrition et coût | Les 3 apparaissent dans la liste | | ☐ |
| 5. Créer un ingrédient au coût négatif | Message d'erreur affiché, rien n'est créé | | ☐ |
| 6. Créer un ingrédient avec un nom déjà pris | Message d'erreur affiché, rien n'est créé | | ☐ |
| 7. Modifier un ingrédient | La liste affiche les nouvelles valeurs | | ☐ |
| 8. Supprimer un ingrédient | Il disparaît de la liste | | ☐ |
| 9. Se déconnecter puis rouvrir `/ingredients` | Redirection vers la page de connexion | | ☐ |

## 5. Ce qui n'est pas testé (dette de test assumée)

| Zone non couverte | Pourquoi | Quand on la couvre |
| --- | --- | --- |
| Rendu visuel des pages | Les tests vérifient les réponses et les contenus, pas l'affichage | démo manuelle à chaque sprint |
| Taux de couverture du code | Aucun outil de mesure installé | à décider en équipe |
| Droits selon le rôle | Tout utilisateur connecté a les mêmes accès, la gestion des rôles relève de S-05 | avec S-05 |

## 6. Sortie brute de la suite de tests

Sortie de `pytest -v`, chemins absolus de la machine remplacés par des chemins relatifs.

```
collected 74 items

tests/test_app.py::test_TC_T22_03_page_d_accueil_affichee PASSED         [  1%]
tests/test_app.py::test_TC_T22_04_page_d_accueil_charge_la_feuille_de_style PASSED [  2%]
tests/test_app.py::test_TC_T22_05_sante_verifie_la_base PASSED           [  4%]
tests/test_app.py::test_TC_T22_06_route_inconnue_renvoie_404 PASSED      [  5%]
tests/test_calculs.py::test_TC_S04_01_cout_une_ligne PASSED              [  6%]
tests/test_calculs.py::test_TC_S04_02_cout_somme_des_lignes PASSED       [  8%]
tests/test_calculs.py::test_TC_S04_03_cout_liste_vide_vaut_zero PASSED   [  9%]
tests/test_calculs.py::test_TC_S04_04_nutrition_une_ligne_garde_les_valeurs_de_l_ingredient PASSED [ 10%]
tests/test_calculs.py::test_TC_S04_05_nutrition_moyenne_ponderee_par_la_quantite PASSED [ 12%]
tests/test_calculs.py::test_TC_S04_06_nutrition_liste_vide_refusee PASSED [ 13%]
tests/test_calculs.py::test_TC_S04_07_nutrition_quantite_totale_nulle_refusee PASSED [ 14%]
tests/test_calculs.py::test_TC_S04_08_allergenes_union_triee_sans_doublon PASSED [ 16%]
tests/test_calculs.py::test_TC_S04_09_allergenes_ingredients_sans_allergene PASSED [ 17%]
tests/test_calculs.py::test_TC_S04_10_allergenes_liste_vide PASSED       [ 18%]
tests/test_connexion.py::test_TC_S01_05_page_de_connexion_affichee PASSED [ 20%]
tests/test_connexion.py::test_TC_S01_06_connexion_valide_ouvre_une_session PASSED [ 21%]
tests/test_connexion.py::test_TC_S01_07_cookie_de_session_inaccessible_au_javascript PASSED [ 22%]
tests/test_connexion.py::test_TC_S01_08_mauvais_mot_de_passe_refuse PASSED [ 24%]
tests/test_connexion.py::test_TC_S01_09_compte_inconnu_meme_reponse PASSED [ 25%]
tests/test_connexion.py::test_TC_S01_10_page_protegee_sans_session_redirige PASSED [ 27%]
tests/test_connexion.py::test_TC_S01_11_jeton_invalide_redirige PASSED   [ 28%]
tests/test_connexion.py::test_TC_S01_12_page_protegee_accessible_une_fois_connecte PASSED [ 29%]
tests/test_connexion.py::test_TC_S01_13_deconnexion_efface_le_cookie PASSED [ 31%]
tests/test_connexion.py::test_TC_S01_14_deconnexion_invalide_le_jeton_copie PASSED [ 32%]
tests/test_database.py::test_TC_T22_01_cles_etrangeres_actives PASSED    [ 33%]
tests/test_database.py::test_TC_T22_02_init_db_cree_les_tables_declarees PASSED [ 35%]
tests/test_ingredients.py::test_TC_S02_01_creation_d_un_ingredient PASSED [ 36%]
tests/test_ingredients.py::test_TC_S02_02_nom_obligatoire PASSED         [ 37%]
tests/test_ingredients.py::test_TC_S02_03_cout_negatif_refuse PASSED     [ 39%]
tests/test_ingredients.py::test_TC_S02_04_nom_unique PASSED              [ 40%]
tests/test_ingredients.py::test_TC_S02_05_valeur_non_numerique_affichee_a_l_utilisateur PASSED [ 41%]
tests/test_ingredients.py::test_TC_S02_06_valeur_non_finie_refusee PASSED [ 43%]
tests/test_ingredients.py::test_TC_S02_07_virgule_decimale_acceptee PASSED [ 44%]
tests/test_ingredients.py::test_TC_S02_08_allergene_inconnu_refuse PASSED [ 45%]
tests/test_ingredients.py::test_TC_S02_09_saisie_conservee_apres_une_erreur PASSED [ 47%]
tests/test_ingredients.py::test_TC_S02_10_liste_des_ingredients PASSED   [ 48%]
tests/test_ingredients.py::test_TC_S02_11_formulaire_de_creation PASSED  [ 50%]
tests/test_ingredients.py::test_TC_S02_12_formulaire_de_modification_prerempli PASSED [ 51%]
tests/test_ingredients.py::test_TC_S02_13_modification PASSED            [ 52%]
tests/test_ingredients.py::test_TC_S02_14_modification_sans_changer_le_nom PASSED [ 54%]
tests/test_ingredients.py::test_TC_S02_15_modification_vers_un_nom_pris_refusee PASSED [ 55%]
tests/test_ingredients.py::test_TC_S02_16_suppression PASSED             [ 56%]
tests/test_ingredients.py::test_TC_S02_17_ingredient_inexistant_404 PASSED [ 58%]
tests/test_ingredients.py::test_TC_S02_18_ecriture_refusee_sans_session PASSED [ 59%]
tests/test_ingredients.py::test_TC_S02_19_allergenes_reglementaires_charges_une_seule_fois PASSED [ 60%]
tests/test_recettes.py::test_TC_S03_01_recette_creee_en_brouillon PASSED [ 62%]
tests/test_recettes.py::test_TC_S03_02_supprimer_la_recette_supprime_ses_lignes PASSED [ 63%]
tests/test_recettes.py::test_TC_S03_03_ingredient_d_une_recette_protege_en_base PASSED [ 64%]
tests/test_recettes.py::test_TC_S03_04_creation_par_formulaire PASSED    [ 66%]
tests/test_recettes.py::test_TC_S03_05_case_vegetarien_decochee PASSED   [ 67%]
tests/test_recettes.py::test_TC_S03_06_lignes_vides_ignorees PASSED      [ 68%]
tests/test_recettes.py::test_TC_S03_07_saisie_invalide_refusee[champs0-Le titre est obligatoire.] PASSED [ 70%]
tests/test_recettes.py::test_TC_S03_07_saisie_invalide_refusee[champs1-Type de plat inconnu.] PASSED [ 71%]
tests/test_recettes.py::test_TC_S03_07_saisie_invalide_refusee[champs2-La proc\xe9dure est obligatoire.] PASSED [ 72%]
tests/test_recettes.py::test_TC_S03_07_saisie_invalide_refusee[champs3-Ajouter au moins un ingr\xe9dient.] PASSED [ 74%]
tests/test_recettes.py::test_TC_S03_07_saisie_invalide_refusee[champs4-La quantit\xe9 doit \xeatre un nombre positif, en grammes.] PASSED [ 75%]
tests/test_recettes.py::test_TC_S03_07_saisie_invalide_refusee[champs5-La quantit\xe9 doit \xeatre un nombre positif, en grammes.] PASSED [ 77%]
tests/test_recettes.py::test_TC_S03_07_saisie_invalide_refusee[champs6-La quantit\xe9 doit \xeatre un nombre positif, en grammes.] PASSED [ 78%]
tests/test_recettes.py::test_TC_S03_07_saisie_invalide_refusee[champs7-La quantit\xe9 doit \xeatre un nombre positif, en grammes.] PASSED [ 79%]
tests/test_recettes.py::test_TC_S03_07_saisie_invalide_refusee[champs8-Ingr\xe9dient inconnu.] PASSED [ 81%]
tests/test_recettes.py::test_TC_S03_08_saisie_conservee_apres_une_erreur PASSED [ 82%]
tests/test_recettes.py::test_TC_S03_09_liste_des_recettes PASSED         [ 83%]
tests/test_recettes.py::test_TC_S03_10_formulaire_de_creation PASSED     [ 85%]
tests/test_recettes.py::test_TC_S03_11_formulaire_de_modification_prerempli PASSED [ 86%]
tests/test_recettes.py::test_TC_S03_12_modification_remplace_les_lignes PASSED [ 87%]
tests/test_recettes.py::test_TC_S03_13_modification_invalide_sans_effet PASSED [ 89%]
tests/test_recettes.py::test_TC_S03_14_suppression PASSED                [ 90%]
tests/test_recettes.py::test_TC_S03_15_recette_inexistante_404 PASSED    [ 91%]
tests/test_recettes.py::test_TC_S03_16_pages_protegees PASSED            [ 93%]
tests/test_recettes.py::test_TC_S03_17_suppression_d_un_ingredient_utilise_refusee PASSED [ 94%]
tests/test_utilisateur.py::test_TC_S01_01_mot_de_passe_stocke_hache PASSED [ 95%]
tests/test_utilisateur.py::test_TC_S01_02_verification_du_mot_de_passe PASSED [ 97%]
tests/test_utilisateur.py::test_TC_S01_03_deux_hachages_du_meme_mot_de_passe_different PASSED [ 98%]
tests/test_utilisateur.py::test_TC_S01_04_identifiant_unique PASSED      [100%]

=============================== warnings summary ===============================
.venv/lib/python3.12/site-packages/fastapi/testclient.py:1
  .venv/lib/python3.12/site-packages/fastapi/testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
    from starlette.testclient import TestClient as TestClient  # noqa

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
======================== 74 passed, 1 warning in 4.31s =========================
```
