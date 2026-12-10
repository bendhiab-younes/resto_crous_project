from datetime import date
from types import SimpleNamespace

import pytest

from app.models import Allergene, Ingredient, Role
from app.pdf import pdf_menu
from tests.test_menus import ajouter_recette, creer_menu, intendant, plats  # noqa: F401


def menu_simple():
    return SimpleNamespace(
        jour=date(2026, 12, 14),
        semaine_cycle=1,
        lignes=[
            SimpleNamespace(emplacement="PROTEINE", recette=SimpleNamespace(titre="Poulet rôti")),
            SimpleNamespace(emplacement="PROTEINE", recette=SimpleNamespace(titre="Colin")),
            SimpleNamespace(emplacement="FECULENT", recette=SimpleNamespace(titre="Riz")),
            SimpleNamespace(emplacement="LEGUME", recette=SimpleNamespace(titre="Haricots")),
            SimpleNamespace(emplacement="VEGETARIEN", recette=SimpleNamespace(titre="Curry")),
        ],
    )


@pytest.fixture
def farine(db):
    ingredient = Ingredient(
        nom="Farine",
        cout_par_kg=1,
        calories=100,
        proteines=1,
        glucides=1,
        lipides=1,
        allergenes=[Allergene(nom="Gluten")],
    )
    db.add(ingredient)
    db.commit()
    return ingredient


def test_TC_S16_01_pdf_menu_genere_un_document_pdf():
    assert pdf_menu(menu_simple(), ["Gluten", "Lait"]).startswith(b"%PDF")


def test_TC_S16_02_pdf_menu_sans_allergene():
    assert pdf_menu(menu_simple(), []).startswith(b"%PDF")


def test_TC_S16_03_telechargement_du_pdf_d_un_menu(intendant, db, plats):
    menu = creer_menu(db, plats)

    reponse = intendant.get(f"/menus/{menu.id}/pdf")

    assert reponse.status_code == 200
    assert reponse.headers["content-type"] == "application/pdf"
    assert "menu-2026-12-14.pdf" in reponse.headers["content-disposition"]
    assert reponse.content.startswith(b"%PDF")


def test_TC_S16_04_pdf_avec_les_allergenes_du_menu(intendant, db, plats, monkeypatch):
    menu = creer_menu(db, plats)
    recus = {}

    def faux_pdf(menu, allergenes):
        recus["allergenes"] = allergenes
        return b"%PDF-faux"

    monkeypatch.setattr("app.routers.menus.pdf_menu", faux_pdf)
    intendant.get(f"/menus/{menu.id}/pdf")

    assert recus["allergenes"] == ["Gluten"]


def test_TC_S16_05_reserve_a_l_intendant(client_avec_role, db, plats):
    menu = creer_menu(db, plats)
    chef = client_avec_role(Role.GESTION_CENTRALE)

    assert chef.get(f"/menus/{menu.id}/pdf").status_code == 403


def test_TC_S16_06_menu_inexistant_404(intendant):
    assert intendant.get("/menus/999/pdf").status_code == 404


def test_TC_S16_07_bouton_sur_le_detail(intendant, db, plats):
    menu = creer_menu(db, plats)

    assert f'href="/menus/{menu.id}/pdf"' in intendant.get(f"/menus/{menu.id}").text
