from datetime import date

import pytest
from sqlalchemy import select

from app.models import (
    Ingredient,
    LigneMenu,
    LigneRecette,
    Menu,
    Recette,
    Role,
    StatutRecette,
    TypePlat,
)

JOUR = "2026-12-14"


@pytest.fixture
def intendant(client_avec_role):
    return client_avec_role(Role.INTENDANT)


@pytest.fixture
def farine(db):
    ingredient = Ingredient(
        nom="Farine", cout_par_kg=1, calories=100, proteines=1, glucides=1, lipides=1
    )
    db.add(ingredient)
    db.commit()
    return ingredient


def ajouter_recette(db, auteur, ingredient, titre, type_plat, statut=StatutRecette.VALIDEE):
    recette = Recette(
        titre=titre,
        type=type_plat,
        vegetarien=type_plat is TypePlat.VEGETARIEN,
        procedure="Cuire.",
        statut=statut,
        auteur=auteur,
        lignes=[LigneRecette(ingredient=ingredient, quantite=100)],
    )
    db.add(recette)
    db.commit()
    return recette


@pytest.fixture
def plats(db, utilisateur, farine):
    return {
        "proteine_1": ajouter_recette(db, utilisateur, farine, "Poulet rôti", TypePlat.PROTEINE),
        "proteine_2": ajouter_recette(db, utilisateur, farine, "Filet de colin", TypePlat.PROTEINE),
        "feculent": ajouter_recette(db, utilisateur, farine, "Riz pilaf", TypePlat.FECULENT),
        "legume": ajouter_recette(db, utilisateur, farine, "Haricots verts", TypePlat.LEGUME),
        "vegetarien": ajouter_recette(db, utilisateur, farine, "Curry de lentilles", TypePlat.VEGETARIEN),
    }


def donnees(plats, jour=JOUR, **champs):
    return {"jour": jour, **{champ: str(recette.id) for champ, recette in plats.items()}, **champs}


def poster(client, plats, url="/menus", **champs):
    return client.post(url, data=donnees(plats, **champs), follow_redirects=False)


def creer_menu(db, plats, jour=date(2026, 12, 14)):
    menu = Menu(
        jour=jour,
        lignes=[LigneMenu(recette=recette, emplacement=recette.type) for recette in plats.values()],
    )
    db.add(menu)
    db.commit()
    return menu


def menus(db):
    return db.scalars(select(Menu)).all()


def test_TC_S09_01_creation_d_un_menu_complet(intendant, db, plats):
    reponse = poster(intendant, plats)

    menu = db.scalar(select(Menu))
    assert reponse.status_code == 303
    assert reponse.headers["location"] == f"/menus/{menu.id}"
    assert menu.jour == date(2026, 12, 14)
    assert sorted(ligne.recette.titre for ligne in menu.lignes) == sorted(
        recette.titre for recette in plats.values()
    )
    assert [ligne.emplacement for ligne in menu.lignes].count(TypePlat.PROTEINE) == 2


def test_TC_S09_02_emplacement_vide_refuse(intendant, db, plats):
    reponse = poster(intendant, plats, legume="")

    assert reponse.status_code == 422
    assert "Choisir une recette validée de ce type." in reponse.text
    assert menus(db) == []


def test_TC_S09_03_recette_d_un_autre_type_refusee(intendant, db, plats):
    reponse = poster(intendant, plats, legume=str(plats["feculent"].id))

    assert reponse.status_code == 422
    assert menus(db) == []


def test_TC_S09_04_deux_fois_la_meme_proteine_refusee(intendant, db, plats):
    reponse = poster(intendant, plats, proteine_2=str(plats["proteine_1"].id))

    assert reponse.status_code == 422
    assert "Choisir deux protéines différentes." in reponse.text
    assert menus(db) == []


def test_TC_S09_05_saisie_conservee_apres_une_erreur(intendant, plats):
    reponse = poster(intendant, plats, jour="", legume="")

    assert f'value="{plats["feculent"].id}" selected' in reponse.text


def test_TC_S09_06_liste_des_menus(intendant, db, plats):
    creer_menu(db, plats)

    reponse = intendant.get("/menus")

    assert reponse.status_code == 200
    assert "14/12/2026" in reponse.text


def test_TC_S09_07_detail_d_un_menu(intendant, db, plats):
    menu = creer_menu(db, plats)

    texte = intendant.get(f"/menus/{menu.id}").text

    for recette in plats.values():
        assert recette.titre in texte


def test_TC_S09_08_modification_remplace_les_plats(intendant, db, utilisateur, farine, plats):
    menu = creer_menu(db, plats)
    autre = ajouter_recette(db, utilisateur, farine, "Purée", TypePlat.FECULENT)

    reponse = poster(intendant, plats, f"/menus/{menu.id}", feculent=str(autre.id))

    assert reponse.status_code == 303
    db.refresh(menu)
    assert "Purée" in [ligne.recette.titre for ligne in menu.lignes]
    assert len(db.scalars(select(LigneMenu)).all()) == 5


def test_TC_S09_09_suppression(intendant, db, plats):
    menu = creer_menu(db, plats)

    reponse = intendant.post(f"/menus/{menu.id}/supprimer", follow_redirects=False)

    assert reponse.status_code == 303
    assert menus(db) == []
    assert db.scalars(select(LigneMenu)).all() == []


def test_TC_S09_10_reserve_a_l_intendant(client_connecte, db, plats):
    assert client_connecte.get("/menus").status_code == 403
    assert poster(client_connecte, plats).status_code == 403
    assert menus(db) == []


def test_TC_S09_11_sans_session(client, db, plats):
    assert client.get("/menus", follow_redirects=False).status_code == 303
    assert poster(client, plats).status_code == 303
    assert menus(db) == []


def test_TC_S09_12_menu_inexistant_404(intendant, plats):
    assert intendant.get("/menus/999").status_code == 404
    assert poster(intendant, plats, "/menus/999").status_code == 404
    assert intendant.post("/menus/999/supprimer").status_code == 404


def test_TC_S09_13_lien_menus_pour_l_intendant(intendant):
    assert 'href="/menus"' in intendant.get("/").text


@pytest.mark.parametrize(
    "statut", [StatutRecette.BROUILLON, StatutRecette.A_VALIDER, StatutRecette.REFUSEE]
)
def test_TC_S10_01_recette_non_validee_refusee(intendant, db, utilisateur, farine, plats, statut):
    non_validee = ajouter_recette(db, utilisateur, farine, "Gratin", TypePlat.LEGUME, statut)

    reponse = poster(intendant, plats, legume=str(non_validee.id))

    assert reponse.status_code == 422
    assert menus(db) == []


def test_TC_S10_02_formulaire_ne_propose_que_les_recettes_validees(
    intendant, db, utilisateur, farine, plats
):
    ajouter_recette(db, utilisateur, farine, "Gratin brouillon", TypePlat.LEGUME, StatutRecette.BROUILLON)

    texte = intendant.get("/menus/nouveau").text

    assert "Haricots verts" in texte
    assert "Gratin brouillon" not in texte


def test_TC_S10_03_recette_d_un_menu_non_supprimable(client_connecte, db, plats):
    creer_menu(db, plats)
    recette = plats["legume"]

    reponse = client_connecte.post(f"/recettes/{recette.id}/supprimer", follow_redirects=False)

    assert reponse.status_code == 409
    assert "utilisée dans un menu" in reponse.text
    assert db.get(Recette, recette.id) is not None


def test_TC_S11_01_un_seul_menu_par_jour(intendant, db, plats):
    creer_menu(db, plats)

    reponse = poster(intendant, plats)

    assert reponse.status_code == 422
    assert "Un menu existe déjà pour ce jour." in reponse.text
    assert len(menus(db)) == 1


def test_TC_S11_02_date_invalide_refusee(intendant, db, plats):
    reponse = poster(intendant, plats, jour="demain")

    assert reponse.status_code == 422
    assert "Saisir une date valide." in reponse.text
    assert menus(db) == []


def test_TC_S11_03_semaine_du_cycle():
    # 07/12/2026 est en semaine ISO 50 (paire), 14/12/2026 en semaine 51 (impaire).
    assert Menu(jour=date(2026, 12, 7)).semaine_cycle == 2
    assert Menu(jour=date(2026, 12, 14)).semaine_cycle == 1


def test_TC_S11_04_semaine_affichee(intendant, db, plats):
    menu = creer_menu(db, plats)

    assert "Semaine 1 du cycle" in intendant.get(f"/menus/{menu.id}").text


def test_TC_S11_05_modification_vers_un_jour_pris_refusee(intendant, db, plats):
    creer_menu(db, plats)
    autre = creer_menu(db, plats, jour=date(2026, 12, 15))

    reponse = poster(intendant, plats, f"/menus/{autre.id}", jour=JOUR)

    assert reponse.status_code == 422
    db.refresh(autre)
    assert autre.jour == date(2026, 12, 15)


def test_TC_S11_06_modification_sans_changer_le_jour(intendant, db, plats):
    menu = creer_menu(db, plats)

    assert poster(intendant, plats, f"/menus/{menu.id}").status_code == 303
