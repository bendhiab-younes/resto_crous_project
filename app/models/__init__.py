"""Modèles SQLAlchemy : chaque modèle est importé ici pour que `init_db` crée sa table."""

from app.models.ingredient import Allergene, Ingredient
from app.models.menu import LigneMenu, Menu
from app.models.notification import Notification, TypeNotification
from app.models.recette import LigneRecette, Recette, StatutRecette, TypePlat
from app.models.stock import Stock
from app.models.utilisateur import Role, SessionUtilisateur, Utilisateur

__all__ = [
    "Allergene",
    "Ingredient",
    "LigneMenu",
    "LigneRecette",
    "Menu",
    "Notification",
    "Recette",
    "Role",
    "SessionUtilisateur",
    "StatutRecette",
    "Stock",
    "TypeNotification",
    "TypePlat",
    "Utilisateur",
]
