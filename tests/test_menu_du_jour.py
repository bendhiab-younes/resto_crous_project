from datetime import date

import pytest

from app.main import app
from app.models import Ingredient, LigneMenu, LigneRecette, Menu, Recette, StatutRecette, TypePlat
from app.routers.menu_du_jour import aujourd_hui

AUJOURD_HUI = date(2026, 12, 14)


@pytest.fixture(autouse=True)
def jour_fixe():
    app.dependency_overrides[aujourd_hui] = lambda: AUJOURD_HUI
    yield
    app.dependency_overrides.pop(aujourd_hui, None)


@pytest.fixture
def menu(db, utilisateur):
    ingredient = Ingredient(
        nom="Farine", cout_par_kg=1, calories=100, proteines=1, glucides=1, lipides=1
    )
    plats = [
        ("Poulet rôti", TypePlat.PROTEINE),
        ("Filet de colin", TypePlat.PROTEINE),
        ("Riz pilaf", TypePlat.FECULENT),
        ("Haricots verts", TypePlat.LEGUME),
        ("Curry de lentilles", TypePlat.VEGETARIEN),
    ]
    lignes = []
    for titre, type_plat in plats:
        recette = Recette(
            titre=titre,
            type=type_plat,
            vegetarien=type_plat is TypePlat.VEGETARIEN,
            procedure="Cuire.",
            statut=StatutRecette.VALIDEE,
            auteur=utilisateur,
            lignes=[LigneRecette(ingredient=ingredient, quantite=100)],
        )
        lignes.append(LigneMenu(recette=recette, emplacement=type_plat))
    du_jour = Menu(jour=AUJOURD_HUI, lignes=lignes)
    db.add(du_jour)
    db.commit()
    return du_jour


def test_TC_S12_01_menu_du_jour_sans_compte(client, menu):
    reponse = client.get("/menu-du-jour")

    assert reponse.status_code == 200
    for ligne in menu.lignes:
        assert ligne.recette.titre in reponse.text


def test_TC_S12_02_date_et_semaine_du_cycle(client, menu):
    texte = client.get("/menu-du-jour").text

    assert "14/12/2026" in texte
    assert "Semaine 1 du cycle" in texte


def test_TC_S12_03_jour_sans_menu(client, db):
    reponse = client.get("/menu-du-jour")

    assert reponse.status_code == 200
    assert "Aucun menu n'est prévu aujourd'hui." in reponse.text


def test_TC_S12_04_le_menu_d_un_autre_jour_n_est_pas_affiche(client, db, menu):
    app.dependency_overrides[aujourd_hui] = lambda: date(2026, 12, 15)

    texte = client.get("/menu-du-jour").text

    assert "Aucun menu n'est prévu aujourd'hui." in texte
    assert "Poulet rôti" not in texte


def test_TC_S12_05_lien_dans_la_navigation_sans_compte(client):
    assert 'href="/menu-du-jour"' in client.get("/").text


def test_TC_S12_06_lien_dans_la_navigation_une_fois_connecte(client_connecte):
    assert 'href="/menu-du-jour"' in client_connecte.get("/").text
