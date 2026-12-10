from datetime import datetime

import pytest

from app.models import Notification, Role, TypeNotification, Utilisateur


@pytest.fixture
def autre(db):
    compte = Utilisateur(identifiant="autre", role=Role.INTENDANT)
    compte.definir_mot_de_passe("secret")
    db.add(compte)
    db.commit()
    return compte


def notifier(db, utilisateur, message, cree_le=datetime(2026, 12, 10, 9), lue=False):
    notification = Notification(
        utilisateur=utilisateur,
        message=message,
        type=TypeNotification.STOCK_INSUFFISANT,
        cree_le=cree_le,
        lue=lue,
    )
    db.add(notification)
    db.commit()
    return notification


def test_TC_S20_01_liste_les_plus_recentes_d_abord(client_connecte, db, utilisateur):
    notifier(db, utilisateur, "Ancienne", datetime(2026, 12, 9, 8))
    notifier(db, utilisateur, "Récente", datetime(2026, 12, 10, 8))

    reponse = client_connecte.get("/notifications")

    assert reponse.status_code == 200
    assert reponse.text.index("Récente") < reponse.text.index("Ancienne")


def test_TC_S20_02_seulement_celles_de_l_utilisateur(client_connecte, db, utilisateur, autre):
    notifier(db, utilisateur, "Pour moi")
    notifier(db, autre, "Pour un autre")

    texte = client_connecte.get("/notifications").text

    assert "Pour moi" in texte
    assert "Pour un autre" not in texte


def test_TC_S20_03_marquer_comme_lue(client_connecte, db, utilisateur):
    notification = notifier(db, utilisateur, "Stock insuffisant")

    reponse = client_connecte.post(f"/notifications/{notification.id}/lue", follow_redirects=False)

    assert reponse.status_code == 303
    db.refresh(notification)
    assert notification.lue is True


def test_TC_S20_04_notification_d_un_autre_utilisateur_404(client_connecte, db, autre):
    notification = notifier(db, autre, "Pour un autre")

    reponse = client_connecte.post(f"/notifications/{notification.id}/lue")

    assert reponse.status_code == 404
    db.refresh(notification)
    assert notification.lue is False


def test_TC_S20_05_notification_inexistante_404(client_connecte):
    assert client_connecte.post("/notifications/999/lue").status_code == 404


def test_TC_S20_06_lien_avec_le_nombre_de_non_lues(client_connecte, db, utilisateur):
    notifier(db, utilisateur, "Une")
    notifier(db, utilisateur, "Deux")
    notifier(db, utilisateur, "Déjà lue", lue=True)

    assert '<a href="/notifications">Notifications (2)</a>' in client_connecte.get("/").text


def test_TC_S20_07_sans_session(client):
    assert client.get("/notifications", follow_redirects=False).status_code == 303
    assert client.post("/notifications/1/lue", follow_redirects=False).status_code == 303


def test_TC_S20_08_aucune_notification(client_connecte):
    assert "Aucune notification pour le moment." in client_connecte.get("/notifications").text
