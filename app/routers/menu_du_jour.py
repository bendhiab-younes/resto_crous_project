from datetime import date

from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.auth import utilisateur_connecte
from app.database import get_db
from app.models import Menu
from app.templating import templates

router = APIRouter()


def aujourd_hui() -> date:
    return date.today()


@router.get("/menu-du-jour", response_class=HTMLResponse, dependencies=[Depends(utilisateur_connecte)])
def menu_du_jour(
    request: Request, jour: date = Depends(aujourd_hui), db: Session = Depends(get_db)
):
    menu = db.scalar(select(Menu).where(Menu.jour == jour))
    return templates.TemplateResponse(request, "menu-du-jour.html", {"menu": menu, "jour": jour})
