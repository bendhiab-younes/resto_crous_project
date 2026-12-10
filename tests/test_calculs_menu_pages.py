from datetime import date

import pytest

from app.main import app
from app.models import (
    Allergene,
    Ingredient,
    LigneMenu,
    LigneRecette,
    Menu,
    Recette,
    Role,
    StatutRecette,
    TypePlat,
)
from app.routers.menu_du_jour import aujourd_hui

JOUR = date(2026, 12, 14)


@pytest.fixture
def menu(db, utilisateur):
    # Chaque recette : 100 g d'un ingrédient à 5 €/kg, soit 0,50 € ; 5 recettes = 2,50 €.
    # Calories pour 100 g : 100, 200, 300, 400, 500 : moyenne 300.
    gluten = Allergene(nom="Gluten")
    lait = Allergene(nom="Lait")
    plats = [
        ("Poulet rôti", TypePlat.PROTEINE, 100, [gluten]),
        ("Filet de colin", TypePlat.PROTEINE, 200, []),
        ("Riz pilaf", TypePlat.FECULENT, 300, [lait]),
        ("Haricots verts", TypePlat.LEGUME, 400, []),
        ("Curry de lentilles", TypePlat.VEGETARIEN, 500, [gluten]),
    ]
    lignes = []
    for titre, type_plat, calories, allergenes in plats:
        ingredient = Ingredient(
            nom=f"Base {titre}",
            cout_par_kg=5,
            calories=calories,
            proteines=10,
            glucides=10,
            lipides=10,
            allergenes=allergenes,
        )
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
    du_jour = Menu(jour=JOUR, lignes=lignes)
    db.add(du_jour)
    db.commit()
    return du_jour


@pytest.fixture
def detail(client_avec_role, menu):
    return client_avec_role(Role.INTENDANT).get(f"/menus/{menu.id}").text


@pytest.fixture
def menu_du_jour(client, menu):
    app.dependency_overrides[aujourd_hui] = lambda: JOUR
    yield client.get("/menu-du-jour").text
    app.dependency_overrides.pop(aujourd_hui, None)


def test_TC_S13_03_cout_total_sur_le_detail_du_menu(detail):
    assert "2,50 €" in detail


def test_TC_S13_04_pas_de_cout_sur_le_menu_du_jour(menu_du_jour):
    assert "€" not in menu_du_jour


def test_TC_S15_03_allergenes_sur_le_detail_du_menu(detail):
    assert "Gluten, Lait" in detail


def test_TC_S15_04_allergenes_sur_le_menu_du_jour(menu_du_jour):
    assert "Gluten, Lait" in menu_du_jour


def test_TC_S19_03_nutrition_sur_le_detail_du_menu(detail):
    assert "300,0" in detail


def test_TC_S19_04_nutrition_sur_le_menu_du_jour(menu_du_jour):
    assert "300,0" in menu_du_jour
    assert "approximative" in menu_du_jour
