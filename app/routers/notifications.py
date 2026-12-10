from fastapi import APIRouter, Depends, HTTPException, Request, status
from fastapi.responses import HTMLResponse, RedirectResponse
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.auth import exiger_connexion
from app.database import get_db
from app.models import Notification, Utilisateur
from app.templating import templates

router = APIRouter(prefix="/notifications")


@router.get("", response_class=HTMLResponse)
def liste(
    request: Request,
    db: Session = Depends(get_db),
    utilisateur: Utilisateur = Depends(exiger_connexion),
):
    notifications = db.scalars(
        select(Notification)
        .where(Notification.utilisateur_id == utilisateur.id)
        .order_by(Notification.cree_le.desc(), Notification.id.desc())
    ).all()
    return templates.TemplateResponse(
        request, "notifications.html", {"notifications": notifications}
    )


@router.post("/{notification_id}/lue")
def marquer_lue(
    notification_id: int,
    db: Session = Depends(get_db),
    utilisateur: Utilisateur = Depends(exiger_connexion),
):
    notification = db.get(Notification, notification_id)
    # La notification d'un autre utilisateur est traitée comme inexistante (S-20).
    if notification is None or notification.utilisateur_id != utilisateur.id:
        raise HTTPException(status.HTTP_404_NOT_FOUND)
    notification.lue = True
    db.commit()
    return RedirectResponse("/notifications", status_code=status.HTTP_303_SEE_OTHER)
