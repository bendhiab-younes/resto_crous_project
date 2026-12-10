from datetime import date

from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.auth import utilisateur_connecte
from app.calculs import allergenes_menu, nutrition_menu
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
    contexte = {"menu": menu, "jour": jour}
    if menu is not None:
        recettes = [ligne.recette for ligne in menu.lignes]
        contexte |= {
            "allergenes": allergenes_menu(recettes),
            "nutrition": nutrition_menu(recettes),
        }
    return templates.TemplateResponse(request, "menu-du-jour.html", contexte)
