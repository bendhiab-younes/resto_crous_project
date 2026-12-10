from collections.abc import Callable

from fastapi import Depends, HTTPException, Request, status
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Notification, Role, SessionUtilisateur, Utilisateur

COOKIE_SESSION = "session"


def utilisateur_connecte(request: Request, db: Session = Depends(get_db)) -> Utilisateur | None:
    jeton = request.cookies.get(COOKIE_SESSION)
    session = db.get(SessionUtilisateur, jeton) if jeton else None
    utilisateur = session.utilisateur if session else None
    # Lu par base.html pour afficher la navigation.
    request.state.utilisateur = utilisateur
    # Lu par base.html pour le lien « Notifications » (S-20).
    request.state.notifications_non_lues = (
        db.scalar(
            select(func.count())
            .select_from(Notification)
            .where(Notification.utilisateur_id == utilisateur.id, Notification.lue.is_(False))
        )
        if utilisateur
        else 0
    )
    return utilisateur


def exiger_connexion(utilisateur: Utilisateur | None = Depends(utilisateur_connecte)) -> Utilisateur:
    if utilisateur is None:
        raise HTTPException(status.HTTP_303_SEE_OTHER, headers={"Location": "/connexion"})
    return utilisateur


def exiger_role(*roles: Role) -> Callable[..., Utilisateur]:
    def verifier(utilisateur: Utilisateur = Depends(exiger_connexion)) -> Utilisateur:
        if utilisateur.role not in roles:
            raise HTTPException(status.HTTP_403_FORBIDDEN)
        return utilisateur

    return verifier
