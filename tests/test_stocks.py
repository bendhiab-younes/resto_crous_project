import pytest
from sqlalchemy import select

from app.models import Ingredient, Role, Stock


def ajouter_ingredient(db, nom="Farine"):
    ingredient = Ingredient(
        nom=nom, cout_par_kg=1, calories=100, proteines=1, glucides=1, lipides=1
    )
    db.add(ingredient)
    db.commit()
    return ingredient


def test_TC_S07_01_intendant_saisit_et_modifie_un_stock(client_avec_role, db):
    client = client_avec_role(Role.INTENDANT)
    ingredient = ajouter_ingredient(db)

    reponse = client.post(
        f"/stocks/{ingredient.id}",
        data={"quantite_disponible": "1200", "seuil_alerte": "300"},
        follow_redirects=False,
    )

    assert reponse.status_code == 303
    stock = db.scalar(select(Stock))
    assert (stock.quantite_disponible, stock.seuil_alerte) == (1200, 300)
    assert stock.est_suffisant_pour(1000)
    assert not stock.est_suffisant_pour(1500)


def test_TC_S07_02_valeur_negative_refusee(client_avec_role, db):
    client = client_avec_role(Role.INTENDANT)
    ingredient = ajouter_ingredient(db)

    reponse = client.post(
        f"/stocks/{ingredient.id}",
        data={"quantite_disponible": "-1", "seuil_alerte": "300"},
    )

    assert reponse.status_code == 422
    assert "La valeur ne peut pas être négative." in reponse.text
    assert db.scalar(select(Stock)) is None


def test_TC_S07_03_autre_role_interdit(client_avec_role, db):
    client = client_avec_role(Role.CHEF)
    ingredient = ajouter_ingredient(db)

    assert client.get("/stocks").status_code == 403
    assert client.get(f"/stocks/{ingredient.id}").status_code == 403


def test_TC_S07_04_valeur_non_numerique_refusee(client_avec_role, db):
    client = client_avec_role(Role.INTENDANT)
    ingredient = ajouter_ingredient(db)

    reponse = client.post(
        f"/stocks/{ingredient.id}",
        data={"quantite_disponible": "beaucoup", "seuil_alerte": "300"},
    )

    assert reponse.status_code == 422
    assert "Saisir un nombre." in reponse.text
    assert db.scalar(select(Stock)) is None


def ajouter_stock(db, ingredient, quantite, seuil):
    db.add(Stock(ingredient=ingredient, quantite_disponible=quantite, seuil_alerte=seuil))
    db.commit()


def enregistrer(client, ingredient_id, quantite, seuil):
    return client.post(
        f"/stocks/{ingredient_id}",
        data={"quantite_disponible": quantite, "seuil_alerte": seuil},
        follow_redirects=False,
    )


def ligne_de(texte, nom):
    return next(ligne for ligne in texte.split("<tr>") if nom in ligne)


def test_TC_S07_05_modification_d_un_stock_existant(client_avec_role, db):
    client = client_avec_role(Role.INTENDANT)
    ingredient = ajouter_ingredient(db)
    ajouter_stock(db, ingredient, 1200, 300)

    reponse = enregistrer(client, ingredient.id, "800", "100")

    assert reponse.status_code == 303
    stocks = db.scalars(select(Stock)).all()
    assert len(stocks) == 1
    assert (stocks[0].quantite_disponible, stocks[0].seuil_alerte) == (800, 100)


def test_TC_S07_06_liste_des_stocks(client_avec_role, db):
    client = client_avec_role(Role.INTENDANT)
    ajouter_stock(db, ajouter_ingredient(db, "Lait"), 1200, 300)
    ajouter_ingredient(db, "Beurre")

    reponse = client.get("/stocks")

    assert reponse.status_code == 200
    assert reponse.text.index("Beurre") < reponse.text.index("Lait")
    assert "Stock non saisi" in ligne_de(reponse.text, "Beurre")
    assert "1200 g" in ligne_de(reponse.text, "Lait")
    assert "300 g" in ligne_de(reponse.text, "Lait")


def test_TC_S07_07_etat_selon_le_seuil_d_alerte(client_avec_role, db):
    client = client_avec_role(Role.INTENDANT)
    ajouter_stock(db, ajouter_ingredient(db, "Farine"), 300, 300)
    ajouter_stock(db, ajouter_ingredient(db, "Sucre"), 301, 300)

    texte = client.get("/stocks").text

    assert "Sous le seuil" in ligne_de(texte, "Farine")
    assert "Suffisant" in ligne_de(texte, "Sucre")
    assert "Sous le seuil" not in ligne_de(texte, "Sucre")


def test_TC_S07_08_formulaire_prerempli(client_avec_role, db):
    client = client_avec_role(Role.INTENDANT)
    ingredient = ajouter_ingredient(db)
    ajouter_stock(db, ingredient, 1250.5, 300)

    reponse = client.get(f"/stocks/{ingredient.id}")

    assert reponse.status_code == 200
    assert 'value="1250.5"' in reponse.text
    assert 'value="300.0"' in reponse.text


def test_TC_S07_09_seuil_d_alerte_negatif_refuse(client_avec_role, db):
    client = client_avec_role(Role.INTENDANT)
    ingredient = ajouter_ingredient(db)

    reponse = enregistrer(client, ingredient.id, "1200", "-5")

    assert reponse.status_code == 422
    assert "La valeur ne peut pas être négative." in reponse.text
    assert db.scalar(select(Stock)) is None


def test_TC_S07_10_virgule_decimale_acceptee(client_avec_role, db):
    client = client_avec_role(Role.INTENDANT)
    ingredient = ajouter_ingredient(db)

    enregistrer(client, ingredient.id, "1,5", "0,5")

    stock = db.scalar(select(Stock))
    assert (stock.quantite_disponible, stock.seuil_alerte) == (1.5, 0.5)


def test_TC_S07_11_saisie_conservee_apres_une_erreur(client_avec_role, db):
    client = client_avec_role(Role.INTENDANT)
    ingredient = ajouter_ingredient(db)

    reponse = enregistrer(client, ingredient.id, "1250", "-5")

    assert 'value="1250"' in reponse.text
    assert 'value="-5"' in reponse.text


def test_TC_S07_12_ingredient_inexistant_404(client_avec_role, db):
    client = client_avec_role(Role.INTENDANT)

    assert client.get("/stocks/999").status_code == 404
    assert enregistrer(client, 999, "1200", "300").status_code == 404
    assert db.scalar(select(Stock)) is None


@pytest.mark.parametrize("role", [Role.CHEF, Role.GESTION_CENTRALE])
def test_TC_S07_13_saisie_refusee_aux_autres_roles(client_avec_role, db, role):
    client = client_avec_role(role)
    ingredient = ajouter_ingredient(db)

    assert client.get("/stocks").status_code == 403
    assert enregistrer(client, ingredient.id, "1200", "300").status_code == 403
    assert db.scalar(select(Stock)) is None


def test_TC_S07_14_sans_session(client, db):
    ingredient = ajouter_ingredient(db)

    assert client.get("/stocks", follow_redirects=False).status_code == 303
    assert enregistrer(client, ingredient.id, "1200", "300").status_code == 303
    assert db.scalar(select(Stock)) is None


def test_TC_S07_15_stock_supprime_avec_son_ingredient(client_avec_role, db):
    client = client_avec_role(Role.INTENDANT)
    ingredient = ajouter_ingredient(db)
    ajouter_stock(db, ingredient, 1200, 300)

    reponse = client.post(f"/ingredients/{ingredient.id}/supprimer", follow_redirects=False)

    assert reponse.status_code == 303
    assert db.scalar(select(Stock)) is None
