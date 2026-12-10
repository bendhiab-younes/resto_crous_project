"""Création des notifications envoyées aux utilisateurs."""

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.calculs import ingredients_manquants
from app.models import Menu, Notification, Role, Stock, TypeNotification, Utilisateur


def notifier_manquants(db: Session, menu: Menu) -> list[Notification]:
    """Prévient chaque intendant si le stock ne couvre pas toutes les recettes du menu (S-14)."""
    stocks = {stock.ingredient_id: stock.quantite_disponible for stock in db.scalars(select(Stock))}
    lignes = [ligne for plat in menu.lignes for ligne in plat.recette.lignes]
    manquants = ingredients_manquants(lignes, stocks)
    if not manquants:
        return []

    message = (
        f"Stock insuffisant pour le menu du {menu.jour.strftime('%d/%m/%Y')} : "
        + ", ".join(manquants)
        + "."
    )
    intendants = db.scalars(select(Utilisateur).where(Utilisateur.role == Role.INTENDANT))
    notifications = [
        Notification(utilisateur=intendant, message=message, type=TypeNotification.STOCK_INSUFFISANT)
        for intendant in intendants
    ]
    db.add_all(notifications)
    db.commit()
    return notifications
