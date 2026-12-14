# Rapport de tests — Sprint 3 — 10/12/2026

- **Périmètre testé** : stories S-09 à S-20 (tâche T-18). S-17 et S-18, livrées au sprint 2 sans être engagées, sont présentées au PO avec le sprint 3.
- **Responsable des tests** : Youssef Essid
- **Environnement** : Python 3.12.10, SQLite, `pytest 9.2.0`, Windows 11
- **Commande** : `pytest -v`, sur `main` au commit `4f9e128`, après le merge de T-39 et la correction de B-04

## 1. Synthèse

| Indicateur | Valeur |
| --- | --- |
| Cas de test exécutés | 73 (S-09 à S-20) |
| Réussis | 73 |
| Échoués | 0 |
| Non exécutés (bloqués) | 0 |
| Couverture (si mesurée) | non mesurée |

Une fonction de test à plusieurs variantes compte pour une ligne dans le tableau, et pour autant de cas que de variantes dans ce total.

Verdict : *les tests automatisés de S-09 à S-20 sont tous réussis ; le périmètre a été validé par le PO le 10/12 (`docs/reunions/CR-S3-revue.md`).*

## 2. Cas de test

| ID | Story | Niveau | Cas testé | Résultat attendu | Résultat obtenu | Statut |
| --- | --- | --- | --- | --- | --- | --- |
| TC-S09-01 | S-09 | API | Créer un menu complet | Redirection vers le menu, jour et 5 recettes enregistrés, dont 2 protéines | Conforme | ✅ |
| TC-S09-02 | S-09 | API (cas d'erreur) | Emplacement laissé vide | Refus 422, message, rien d'enregistré | Conforme | ✅ |
| TC-S09-03 | S-09 | API (cas d'erreur) | Recette d'un autre type à un emplacement | Refus 422, rien d'enregistré | Conforme | ✅ |
| TC-S09-04 | S-09 | API (cas d'erreur) | Deux fois la même protéine | Refus 422, message, rien d'enregistré | Conforme | ✅ |
| TC-S09-05 | S-09 | API (cas d'erreur) | Saisie après une erreur | La saisie reste dans le formulaire | Conforme | ✅ |
| TC-S09-06 | S-09 | API | Liste des menus | Menu affiché avec sa date | Conforme | ✅ |
| TC-S09-07 | S-09 | API | Détail d'un menu | Les 5 recettes affichées | Conforme | ✅ |
| TC-S09-08 | S-09 | API | Modification | Plat remplacé, toujours 5 lignes | Conforme | ✅ |
| TC-S09-09 | S-09 | API | Suppression | Menu et lignes supprimés | Conforme | ✅ |
| TC-S09-10 | S-09 | API (cas d'erreur) | Accès par le chef | Refus 403, rien d'enregistré | Conforme | ✅ |
| TC-S09-11 | S-09 | API (cas d'erreur) | Accès sans session | Redirection, rien d'enregistré | Conforme | ✅ |
| TC-S09-12 | S-09 | API (cas d'erreur) | Menu inexistant | Réponse 404 sur le détail, la modification et la suppression | Conforme | ✅ |
| TC-S09-13 | S-09 | API | Navigation de l'intendant | Lien vers les menus | Conforme | ✅ |
| TC-S10-01 | S-10 | API (cas d'erreur) | Recette non validée dans un menu | Refus 422, rien d'enregistré | Conforme (3 variantes) | ✅ |
| TC-S10-02 | S-10 | API | Formulaire de menu | Seules les recettes validées sont proposées | Conforme | ✅ |
| TC-S10-03 | S-10 | API (cas d'erreur) | Suppression d'une recette utilisée dans un menu | Refus 409, message, recette conservée | Conforme | ✅ |
| TC-S11-01 | S-11 | API (cas d'erreur) | Deuxième menu pour le même jour | Refus 422, message, un seul menu | Conforme | ✅ |
| TC-S11-02 | S-11 | API (cas d'erreur) | Date invalide | Refus 422, message, rien d'enregistré | Conforme | ✅ |
| TC-S11-03 | S-11 | unitaire | Semaine du cycle | Semaine 2 le 07/12/2026, semaine 1 le 14/12/2026 | Conforme | ✅ |
| TC-S11-04 | S-11 | API | Semaine sur le détail du menu | « Semaine 1 du cycle » | Conforme | ✅ |
| TC-S11-05 | S-11 | API (cas d'erreur) | Modification vers un jour déjà pris | Refus 422, jour inchangé | Conforme | ✅ |
| TC-S11-06 | S-11 | API | Modification sans changer le jour | Acceptée | Conforme | ✅ |
| TC-S12-01 | S-12 | API | Menu du jour sans compte | Page affichée avec les 5 recettes | Conforme | ✅ |
| TC-S12-02 | S-12 | API | Date et semaine du cycle | « 14/12/2026 », « Semaine 1 du cycle » | Conforme | ✅ |
| TC-S12-03 | S-12 | API | Jour sans menu | « Aucun menu n'est prévu aujourd'hui. » | Conforme | ✅ |
| TC-S12-04 | S-12 | API | Menu d'un autre jour | Non affiché | Conforme | ✅ |
| TC-S12-05 | S-12 | API | Navigation sans compte | Lien vers le menu du jour | Conforme | ✅ |
| TC-S12-06 | S-12 | API | Navigation une fois connecté | Lien vers le menu du jour | Conforme | ✅ |
| TC-S13-01 | S-13 | unitaire | Coût d'un menu | 3 € (2 € + 1 €) | Conforme | ✅ |
| TC-S13-02 | S-13 | unitaire | Coût d'un menu vide | 0 | Conforme | ✅ |
| TC-S13-03 | S-13 | API | Coût sur le détail du menu | 2,50 € | Conforme | ✅ |
| TC-S13-04 | S-13 | API | Menu du jour | Aucun coût affiché | Conforme | ✅ |
| TC-S14-01 | S-14 | unitaire | Stock insuffisant pour un menu | Une notification non lue par intendant, avec la date du menu et l'ingrédient ; gestion centrale non notifiée | Conforme | ✅ |
| TC-S14-02 | S-14 | unitaire | Stock suffisant | Aucune notification | Conforme | ✅ |
| TC-S14-03 | S-14 | unitaire | Ingrédient sans stock saisi | Une notification | Conforme | ✅ |
| TC-S14-04 | S-14 | API | Création d'un menu sans stock suffisant | L'intendant est notifié | Conforme | ✅ |
| TC-S14-05 | S-14 | API | Modification d'un menu sans stock suffisant | Une notification | Conforme | ✅ |
| TC-S14-06 | S-14 | API (cas d'erreur) | Menu refusé à la saisie | Aucune notification | Conforme | ✅ |
| TC-S15-01 | S-15 | unitaire | Allergènes d'un menu | Union triée, sans doublon : Gluten, Lait, Œufs | Conforme | ✅ |
| TC-S15-02 | S-15 | unitaire | Menu sans allergène | Liste vide | Conforme | ✅ |
| TC-S15-03 | S-15 | API | Allergènes sur le détail du menu | « Gluten, Lait » | Conforme | ✅ |
| TC-S15-04 | S-15 | API | Allergènes sur le menu du jour | « Gluten, Lait » | Conforme | ✅ |
| TC-S16-01 | S-16 | unitaire | PDF d'un menu | Document PDF | Conforme | ✅ |
| TC-S16-02 | S-16 | unitaire | PDF d'un menu sans allergène | Document PDF | Conforme | ✅ |
| TC-S16-03 | S-16 | API | Téléchargement du PDF | PDF nommé `menu-2026-12-14.pdf` | Conforme | ✅ |
| TC-S16-04 | S-16 | API | Allergènes transmis au PDF | Gluten | Conforme | ✅ |
| TC-S16-05 | S-16 | API (cas d'erreur) | Accès par la gestion centrale | Refus 403 | Conforme | ✅ |
| TC-S16-06 | S-16 | API (cas d'erreur) | Menu inexistant | Réponse 404 | Conforme | ✅ |
| TC-S16-07 | S-16 | API | Bouton sur le détail du menu | Lien vers le PDF | Conforme | ✅ |
| TC-S17-01 | S-17 | unitaire | PDF d'une recette | Document PDF | Conforme | ✅ |
| TC-S17-02 | S-17 | unitaire | Recette sans allergène, procédure longue | PDF de plusieurs pages | Conforme | ✅ |
| TC-S17-03 | S-17 | API | Téléchargement d'une recette validée | PDF nommé `recette-<id>.pdf` | Conforme | ✅ |
| TC-S17-04 | S-17 | API (cas d'erreur) | Recette non validée | Refus 409, message | Conforme (3 variantes) | ✅ |
| TC-S17-05 | S-17 | API (cas d'erreur) | Recette inexistante | Réponse 404 | Conforme | ✅ |
| TC-S17-06 | S-17 | API (cas d'erreur) | Téléchargement sans session | Redirection | Conforme | ✅ |
| TC-S17-07 | S-17 | API | Lien sur une recette validée | Visible | Conforme | ✅ |
| TC-S17-08 | S-17 | API | Lien sur un brouillon | Masqué | Conforme | ✅ |
| TC-S19-01 | S-19 | unitaire | Nutrition approximative d'un menu | Moyenne des recettes : 150 kcal, 15 g de protéines | Conforme | ✅ |
| TC-S19-02 | S-19 | unitaire (cas d'erreur) | Nutrition d'un menu vide | `ValueError` | Conforme | ✅ |
| TC-S19-03 | S-19 | API | Nutrition sur le détail du menu | 300,0 kcal | Conforme | ✅ |
| TC-S19-04 | S-19 | API | Nutrition sur le menu du jour | 300,0 kcal, mention « approximative » | Conforme | ✅ |
| TC-S20-01 | S-20 | API | Liste des notifications | Les plus récentes d'abord | Conforme | ✅ |
| TC-S20-02 | S-20 | API | Notifications d'un autre utilisateur | Non affichées | Conforme | ✅ |
| TC-S20-03 | S-20 | API | Marquer comme lue | Redirection, notification lue | Conforme | ✅ |
| TC-S20-04 | S-20 | API (cas d'erreur) | Marquer la notification d'un autre utilisateur | Réponse 404, notification inchangée | Conforme | ✅ |
| TC-S20-05 | S-20 | API (cas d'erreur) | Notification inexistante | Réponse 404 | Conforme | ✅ |
| TC-S20-06 | S-20 | API | Lien dans la navigation | « Notifications (2) » : nombre de non lues | Conforme | ✅ |
| TC-S20-07 | S-20 | API (cas d'erreur) | Accès sans session | Redirection | Conforme | ✅ |
| TC-S20-08 | S-20 | API | Aucune notification | « Aucune notification pour le moment. » | Conforme | ✅ |

### Correspondance avec les critères d'acceptation

S-09 à S-20 n'ont pas de critères d'acceptation écrits dans leur issue. Elles sont comparées au texte de la story.

| Story | Critère | Cas de test |
| --- | --- | --- |
| S-09 | Composer un menu : 2 protéines, 1 féculent, 1 légume, 1 végétarien | 01 à 05 |
| S-09 | Consulter, modifier et supprimer un menu | 06 à 09, 12 |
| S-09 | Réservé à l'intendant | 10, 11, 13 |
| S-10 | Seules les recettes validées sont utilisables | 01, 02 |
| S-10 | Une recette d'un menu ne peut pas être supprimée | 03 |
| S-11 | Un menu pour un jour | 01, 02, 05, 06 |
| S-11 | Semaine du cycle de 2 semaines | 03, 04 |
| S-12 | Menu du jour consultable, même sans compte | 01, 02, 05, 06 |
| S-12 | Jour sans menu | 03, 04 |
| S-13 | Voir le coût total d'un menu | 01 à 03 |
| S-13 | Coût non affiché aux usagers | 04 |
| S-14 | Notification si un ingrédient manque pour un menu | 01, 03, 04, 05 |
| S-14 | Pas de notification sinon | 02, 06 |
| S-15 | Voir les allergènes d'un menu | 01 à 04 |
| S-16 | PDF du menu avec ses allergènes | 01 à 04, 07 |
| S-16 | Accès refusé ou menu inexistant | 05, 06 |
| S-17 | PDF d'une recette validée | 01, 02, 03, 07 |
| S-17 | Seule une recette validée est imprimable | 04, 08 |
| S-17 | Recette inexistante ou accès sans session | 05, 06 |
| S-18 | Voir coût et allergènes pendant la validation | TC-S08-09, TC-S08-23 (voir section 5) |
| S-19 | Voir la valeur nutritionnelle approximative d'un menu | 01 à 04 |
| S-20 | Consulter ses notifications | 01, 02, 08 |
| S-20 | Marquer une notification comme lue | 03, 04, 05 |
| S-20 | Nombre de notifications non lues visible | 06 |
| S-20 | Accès sans session refusé | 07 |

## 3. Anomalies relevées

Aucun cas de test de S-09 à S-20 n'échoue, et aucune nouvelle anomalie n'a été relevée. Les anomalies B-01 à B-03 du rapport du sprint 2 restent ouvertes ; B-04 a été corrigée le 10/12/2026.

| # | Cas de test | Description | Gravité | Décision | Statut |
| --- | --- | --- | --- | --- | --- |
| — | — | — | — | — | — |

*Gravité* — **bloquante** : empêche d'utiliser la fonctionnalité · **majeure** : résultat faux ou
contournement nécessaire · **mineure** : gêne sans conséquence fonctionnelle.

## 4. Tests manuels d'acceptation (démo PO)

Répétition à blanc du 13/12/2026 sur une base de démo neuve, parcours complet joué par requêtes HTTP sur l'application lancée (comptes `chef` et `intendant`). La démo devant le PO a lieu le 14/12.

| Étape du scénario | Attendu | Observé | OK |
| --- | --- | --- | --- |
| 1. Ouvrir `/ingredients` sans session | Pas d'accès sans session | Redirection vers `/connexion` | ☑ |
| 2. Créer un ingrédient au coût négatif, puis corriger | Saisie refusée, puis ingrédient créé | Refus 422 : « Le coût ne peut pas être négatif. » ; ingrédient créé après correction | ☑ |
| 3. Fiche « Crêpes » | Coût, nutrition, allergènes calculés | 1,52 € ; Gluten, Lait, Œufs ; 160,8 kcal, 6,6 g de protéines, 23,9 g de glucides, 3,9 g de lipides (pour 100 g) | ☑ |
| 4. Proposer la recette | Statut « à valider » | Statut « À valider » | ☑ |
| 5. Validations, puis Crêpes avec 0 g d'œufs | Ingrédient manquant, validation impossible | « Le stock est insuffisant pour : Œufs » ; bouton « Valider » absent de la page ; un envoi direct est refusé (409) | ☑ |
| 6. Stock des œufs à 2000 g, puis valider | Recette validée | Statut « Validée » | ☑ |
| 7. PDF de la recette | Document PDF | PDF valide, 2 243 octets | ☑ |
| 8. Composer le menu du jour (2 protéines, féculent, légume, végétarien) | Menu enregistré, recettes validées uniquement | Menu créé avec les 5 recettes | ☑ |
| 9. Ouvrir le menu | Coût, allergènes, nutrition approximative | 5,34 € ; allergène Poissons ; 248,0 kcal, 11,6 g, 17,1 g, 14,9 g (moyenne pour 100 g) | ☑ |
| 10. PDF du menu | Document PDF | PDF valide, 2 137 octets | ☑ |
| 11. Notifications | Ingrédient manquant pour le menu | « Stock insuffisant pour le menu du 13/12/2026 : Huile d'olive. » | ☑ |
| 12. Menu du jour sans compte | Menu consultable | Page affichée, avec « Poulet rôti » | ☑ |

## 5. Ce qui n'est pas testé (dette de test assumée)

| Zone non couverte | Pourquoi | Quand on la couvre |
| --- | --- | --- |
| Cas de test au nom de S-18 | Aucun test ne porte l'identifiant `TC_S18` ; S-18 est vérifiée par TC-S08-09 (coût, allergènes et nutrition sur la page de validation) et TC-S08-23, écrits pour S-08 | Non prévu : la couverture existe sous l'identifiant de S-08 |
| Contenu visuel des PDF et des pages | Les tests vérifient que le document est un PDF et les données transmises, pas son rendu | Démo au PO |

## 6. Sortie brute de la suite de tests

Lignes de `pytest -v` pour S-09 à S-20 :

```
tests/test_calculs.py::test_TC_S13_01_cout_d_un_menu PASSED
tests/test_calculs.py::test_TC_S13_02_cout_d_un_menu_vide PASSED
tests/test_calculs.py::test_TC_S15_01_allergenes_d_un_menu_tries_sans_doublon PASSED
tests/test_calculs.py::test_TC_S15_02_menu_sans_allergene PASSED
tests/test_calculs.py::test_TC_S19_01_nutrition_approximative_moyenne_des_recettes PASSED
tests/test_calculs.py::test_TC_S19_02_nutrition_d_un_menu_vide_refusee PASSED
tests/test_calculs_menu_pages.py::test_TC_S13_03_cout_total_sur_le_detail_du_menu PASSED
tests/test_calculs_menu_pages.py::test_TC_S13_04_pas_de_cout_sur_le_menu_du_jour PASSED
tests/test_calculs_menu_pages.py::test_TC_S15_03_allergenes_sur_le_detail_du_menu PASSED
tests/test_calculs_menu_pages.py::test_TC_S15_04_allergenes_sur_le_menu_du_jour PASSED
tests/test_calculs_menu_pages.py::test_TC_S19_03_nutrition_sur_le_detail_du_menu PASSED
tests/test_calculs_menu_pages.py::test_TC_S19_04_nutrition_sur_le_menu_du_jour PASSED
tests/test_consultation_notifications.py::test_TC_S20_01_liste_les_plus_recentes_d_abord PASSED
tests/test_consultation_notifications.py::test_TC_S20_02_seulement_celles_de_l_utilisateur PASSED
tests/test_consultation_notifications.py::test_TC_S20_03_marquer_comme_lue PASSED
tests/test_consultation_notifications.py::test_TC_S20_04_notification_d_un_autre_utilisateur_404 PASSED
tests/test_consultation_notifications.py::test_TC_S20_05_notification_inexistante_404 PASSED
tests/test_consultation_notifications.py::test_TC_S20_06_lien_avec_le_nombre_de_non_lues PASSED
tests/test_consultation_notifications.py::test_TC_S20_07_sans_session PASSED
tests/test_consultation_notifications.py::test_TC_S20_08_aucune_notification PASSED
tests/test_menu_du_jour.py::test_TC_S12_01_menu_du_jour_sans_compte PASSED
tests/test_menu_du_jour.py::test_TC_S12_02_date_et_semaine_du_cycle PASSED
tests/test_menu_du_jour.py::test_TC_S12_03_jour_sans_menu PASSED
tests/test_menu_du_jour.py::test_TC_S12_04_le_menu_d_un_autre_jour_n_est_pas_affiche PASSED
tests/test_menu_du_jour.py::test_TC_S12_05_lien_dans_la_navigation_sans_compte PASSED
tests/test_menu_du_jour.py::test_TC_S12_06_lien_dans_la_navigation_une_fois_connecte PASSED
tests/test_menu_pdf.py::test_TC_S16_01_pdf_menu_genere_un_document_pdf PASSED
tests/test_menu_pdf.py::test_TC_S16_02_pdf_menu_sans_allergene PASSED
tests/test_menu_pdf.py::test_TC_S16_03_telechargement_du_pdf_d_un_menu PASSED
tests/test_menu_pdf.py::test_TC_S16_04_pdf_avec_les_allergenes_du_menu PASSED
tests/test_menu_pdf.py::test_TC_S16_05_reserve_a_l_intendant PASSED
tests/test_menu_pdf.py::test_TC_S16_06_menu_inexistant_404 PASSED
tests/test_menu_pdf.py::test_TC_S16_07_bouton_sur_le_detail PASSED
tests/test_menus.py::test_TC_S09_01_creation_d_un_menu_complet PASSED
tests/test_menus.py::test_TC_S09_02_emplacement_vide_refuse PASSED
tests/test_menus.py::test_TC_S09_03_recette_d_un_autre_type_refusee PASSED
tests/test_menus.py::test_TC_S09_04_deux_fois_la_meme_proteine_refusee PASSED
tests/test_menus.py::test_TC_S09_05_saisie_conservee_apres_une_erreur PASSED
tests/test_menus.py::test_TC_S09_06_liste_des_menus PASSED
tests/test_menus.py::test_TC_S09_07_detail_d_un_menu PASSED
tests/test_menus.py::test_TC_S09_08_modification_remplace_les_plats PASSED
tests/test_menus.py::test_TC_S09_09_suppression PASSED
tests/test_menus.py::test_TC_S09_10_reserve_a_l_intendant PASSED
tests/test_menus.py::test_TC_S09_11_sans_session PASSED
tests/test_menus.py::test_TC_S09_12_menu_inexistant_404 PASSED
tests/test_menus.py::test_TC_S09_13_lien_menus_pour_l_intendant PASSED
tests/test_menus.py::test_TC_S10_01_recette_non_validee_refusee[BROUILLON] PASSED
tests/test_menus.py::test_TC_S10_01_recette_non_validee_refusee[A_VALIDER] PASSED
tests/test_menus.py::test_TC_S10_01_recette_non_validee_refusee[REFUSEE] PASSED
tests/test_menus.py::test_TC_S10_02_formulaire_ne_propose_que_les_recettes_validees PASSED
tests/test_menus.py::test_TC_S10_03_recette_d_un_menu_non_supprimable PASSED
tests/test_menus.py::test_TC_S11_01_un_seul_menu_par_jour PASSED
tests/test_menus.py::test_TC_S11_02_date_invalide_refusee PASSED
tests/test_menus.py::test_TC_S11_03_semaine_du_cycle PASSED
tests/test_menus.py::test_TC_S11_04_semaine_affichee PASSED
tests/test_menus.py::test_TC_S11_05_modification_vers_un_jour_pris_refusee PASSED
tests/test_menus.py::test_TC_S11_06_modification_sans_changer_le_jour PASSED
tests/test_notifications.py::test_TC_S14_01_stock_insuffisant_notifie_chaque_intendant PASSED
tests/test_notifications.py::test_TC_S14_02_stock_suffisant_aucune_notification PASSED
tests/test_notifications.py::test_TC_S14_03_ingredient_sans_stock_saisi PASSED
tests/test_notifications.py::test_TC_S14_04_creation_d_un_menu_notifie PASSED
tests/test_notifications.py::test_TC_S14_05_modification_d_un_menu_notifie PASSED
tests/test_notifications.py::test_TC_S14_06_menu_refuse_aucune_notification PASSED
tests/test_pdf.py::test_TC_S17_01_pdf_recette_genere_un_document_pdf PASSED
tests/test_pdf.py::test_TC_S17_02_pdf_sans_allergene_et_procedure_longue PASSED
tests/test_recette_pdf.py::test_TC_S17_03_telechargement_d_une_recette_validee PASSED
tests/test_recette_pdf.py::test_TC_S17_04_seule_une_recette_validee_est_imprimable[BROUILLON] PASSED
tests/test_recette_pdf.py::test_TC_S17_04_seule_une_recette_validee_est_imprimable[A_VALIDER] PASSED
tests/test_recette_pdf.py::test_TC_S17_04_seule_une_recette_validee_est_imprimable[REFUSEE] PASSED
tests/test_recette_pdf.py::test_TC_S17_05_recette_inexistante_404 PASSED
tests/test_recette_pdf.py::test_TC_S17_06_telechargement_sans_session PASSED
tests/test_recette_pdf.py::test_TC_S17_07_lien_visible_sur_une_recette_validee PASSED
tests/test_recette_pdf.py::test_TC_S17_08_lien_masque_sur_un_brouillon PASSED
```

Résumé de `pytest -v` sur toute la suite, y compris les tests hors du périmètre S-09 à S-20 :

```
237 passed, 1 warning in 42.62s
```

L'avertissement vient de la bibliothèque de test (`StarletteDeprecationWarning` sur `httpx`), pas du code du projet.
