from datetime import date

from sqlalchemy import select

from app.models import Notification, Role, Stock, TypeNotification, Utilisateur
from app.notifications import notifier_manquants
from tests.test_menus import creer_menu, donnees, farine, intendant, plats  # noqa: F401


def ajouter_utilisateur(db, identifiant, role):
    compte = Utilisateur(identifiant=identifiant, role=role)
    compte.definir_mot_de_passe("secret")
    db.add(compte)
    db.commit()
    return compte


def ajouter_stock(db, ingredient, quantite):
    db.add(Stock(ingredient=ingredient, quantite_disponible=quantite, seuil_alerte=0))
    db.commit()


def notifications(db):
    return db.scalars(select(Notification)).all()


def test_TC_S14_01_stock_insuffisant_notifie_chaque_intendant(db, plats, farine):
    # Les 5 recettes du menu utilisent 100 g de farine chacune : il en faut 500 g.
    ajouter_stock(db, farine, 400)
    intendants = [ajouter_utilisateur(db, f"intendant{n}", Role.INTENDANT) for n in (1, 2)]
    ajouter_utilisateur(db, "gestion", Role.GESTION_CENTRALE)
    menu = creer_menu(db, plats)

    notifier_manquants(db, menu)

    envoyees = notifications(db)
    assert sorted(n.utilisateur.identifiant for n in envoyees) == sorted(
        i.identifiant for i in intendants
    )
    for notification in envoyees:
        assert notification.type is TypeNotification.STOCK_INSUFFISANT
        assert "14/12/2026" in notification.message
        assert "Farine" in notification.message
        assert notification.lue is False
        assert notification.cree_le is not None


def test_TC_S14_02_stock_suffisant_aucune_notification(db, plats, farine):
    ajouter_stock(db, farine, 500)
    ajouter_utilisateur(db, "intendant1", Role.INTENDANT)
    menu = creer_menu(db, plats)

    assert notifier_manquants(db, menu) == []
    assert notifications(db) == []


def test_TC_S14_03_ingredient_sans_stock_saisi(db, plats):
    ajouter_utilisateur(db, "intendant1", Role.INTENDANT)
    menu = creer_menu(db, plats, jour=date(2026, 12, 15))

    notifier_manquants(db, menu)

    assert len(notifications(db)) == 1


def test_TC_S14_04_creation_d_un_menu_notifie(intendant, db, plats):
    intendant.post("/menus", data=donnees(plats), follow_redirects=False)

    envoyees = notifications(db)
    assert len(envoyees) == 1
    assert envoyees[0].utilisateur.role is Role.INTENDANT


def test_TC_S14_05_modification_d_un_menu_notifie(intendant, db, plats):
    menu = creer_menu(db, plats)

    intendant.post(f"/menus/{menu.id}", data=donnees(plats), follow_redirects=False)

    assert len(notifications(db)) == 1


def test_TC_S14_06_menu_refuse_aucune_notification(intendant, db, plats):
    intendant.post("/menus", data=donnees(plats, legume=""), follow_redirects=False)

    assert notifications(db) == []
