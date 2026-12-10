from datetime import date
from typing import Annotated

from fastapi import APIRouter, Depends, Form, HTTPException, Request, status
from fastapi.responses import HTMLResponse, RedirectResponse, Response
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.auth import exiger_role
from app.calculs import allergenes_menu, cout_menu, nutrition_menu
from app.database import get_db
from app.models import LigneMenu, Menu, Recette, Role, StatutRecette, TypePlat
from app.notifications import notifier_manquants
from app.pdf import pdf_menu
from app.templating import templates

router = APIRouter(prefix="/menus", dependencies=[Depends(exiger_role(Role.INTENDANT))])

# Les 5 emplacements d'un menu (S-09) : champ du formulaire et type de plat attendu.
EMPLACEMENTS = (
    ("proteine_1", TypePlat.PROTEINE),
    ("proteine_2", TypePlat.PROTEINE),
    ("feculent", TypePlat.FECULENT),
    ("legume", TypePlat.LEGUME),
    ("vegetarien", TypePlat.VEGETARIEN),
)
MESSAGE_JOUR_PRIS = "Un menu existe déjà pour ce jour."


class FormulaireMenu(BaseModel):
    jour: str = ""
    proteine_1: str = ""
    proteine_2: str = ""
    feculent: str = ""
    legume: str = ""
    vegetarien: str = ""


def recettes_validees_par_type(db: Session) -> dict[str, list[Recette]]:
    recettes = db.scalars(
        select(Recette).where(Recette.statut == StatutRecette.VALIDEE).order_by(Recette.titre)
    )
    par_type: dict[str, list[Recette]] = {type_plat.value: [] for type_plat in TypePlat}
    for recette in recettes:
        par_type[recette.type.value].append(recette)
    return par_type


def saisie_depuis(menu: Menu | None) -> dict:
    if menu is None:
        return FormulaireMenu().model_dump()
    saisie = {"jour": menu.jour.isoformat()}
    restantes = list(menu.lignes)
    for champ, type_plat in EMPLACEMENTS:
        ligne = next(ligne for ligne in restantes if ligne.emplacement is type_plat)
        restantes.remove(ligne)
        saisie[champ] = str(ligne.recette_id)
    return saisie


def afficher_formulaire(
    request: Request,
    db: Session,
    menu: Menu | None,
    saisie: dict,
    erreurs: dict[str, str] | None = None,
) -> HTMLResponse:
    return templates.TemplateResponse(
        request,
        "menus/formulaire.html",
        {
            "menu": menu,
            "recettes_par_type": recettes_validees_par_type(db),
            "emplacements": EMPLACEMENTS,
            "saisie": saisie,
            "erreurs": erreurs or {},
        },
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT if erreurs else status.HTTP_200_OK,
    )


def menu_ou_404(db: Session, menu_id: int) -> Menu:
    menu = db.get(Menu, menu_id)
    if menu is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND)
    return menu


def valider(
    db: Session, formulaire: FormulaireMenu, menu: Menu | None
) -> tuple[date | None, list[LigneMenu], dict[str, str]]:
    erreurs: dict[str, str] = {}
    try:
        jour = date.fromisoformat(formulaire.jour.strip())
    except ValueError:
        jour = None
        erreurs["jour"] = "Saisir une date valide."
    else:
        meme_jour = db.scalar(select(Menu).where(Menu.jour == jour))
        if meme_jour is not None and meme_jour is not menu:
            erreurs["jour"] = MESSAGE_JOUR_PRIS

    # Seules les recettes validées du bon type sont acceptées (S-09, S-10).
    par_type = {
        type_plat: {str(recette.id): recette for recette in recettes}
        for type_plat, recettes in recettes_validees_par_type(db).items()
    }
    lignes = []
    for champ, type_plat in EMPLACEMENTS:
        recette = par_type[type_plat.value].get(getattr(formulaire, champ).strip())
        if recette is None:
            erreurs[champ] = "Choisir une recette validée de ce type."
        else:
            lignes.append(LigneMenu(recette=recette, emplacement=type_plat))
    if "proteine_1" not in erreurs and formulaire.proteine_1 == formulaire.proteine_2:
        erreurs["proteine_2"] = "Choisir deux protéines différentes."
    return jour, lignes, erreurs


def enregistrer(
    request: Request, db: Session, formulaire: FormulaireMenu, menu: Menu | None
) -> HTMLResponse | RedirectResponse:
    jour, lignes, erreurs = valider(db, formulaire, menu)
    if not erreurs:
        cible = menu or Menu()
        cible.jour = jour
        cible.lignes = lignes
        db.add(cible)
        try:
            db.commit()
        except IntegrityError:
            db.rollback()
            erreurs["jour"] = MESSAGE_JOUR_PRIS
        else:
            # Prévient les intendants si le stock ne couvre pas le menu (S-14).
            notifier_manquants(db, cible)
            return RedirectResponse(f"/menus/{cible.id}", status_code=status.HTTP_303_SEE_OTHER)
    return afficher_formulaire(request, db, menu, formulaire.model_dump(), erreurs)


@router.get("", response_class=HTMLResponse)
def liste(request: Request, db: Session = Depends(get_db)):
    menus = db.scalars(select(Menu).order_by(Menu.jour)).all()
    return templates.TemplateResponse(request, "menus/liste.html", {"menus": menus})


@router.get("/nouveau", response_class=HTMLResponse)
def nouveau(request: Request, db: Session = Depends(get_db)):
    return afficher_formulaire(request, db, None, saisie_depuis(None))


@router.post("", response_class=HTMLResponse)
def creer(
    request: Request,
    formulaire: Annotated[FormulaireMenu, Form()],
    db: Session = Depends(get_db),
):
    return enregistrer(request, db, formulaire, None)


@router.get("/{menu_id}", response_class=HTMLResponse)
def detail(request: Request, menu_id: int, db: Session = Depends(get_db)):
    menu = menu_ou_404(db, menu_id)
    recettes = [ligne.recette for ligne in menu.lignes]
    return templates.TemplateResponse(
        request,
        "menus/detail.html",
        {
            "menu": menu,
            "cout": cout_menu(recettes),
            "allergenes": allergenes_menu(recettes),
            "nutrition": nutrition_menu(recettes),
        },
    )


@router.get("/{menu_id}/pdf")
def telecharger_pdf(menu_id: int, db: Session = Depends(get_db)):
    menu = menu_ou_404(db, menu_id)
    return Response(
        pdf_menu(menu, allergenes_menu([ligne.recette for ligne in menu.lignes])),
        media_type="application/pdf",
        headers={"Content-Disposition": f'attachment; filename="menu-{menu.jour.isoformat()}.pdf"'},
    )


@router.get("/{menu_id}/modifier", response_class=HTMLResponse)
def modifier_formulaire(request: Request, menu_id: int, db: Session = Depends(get_db)):
    menu = menu_ou_404(db, menu_id)
    return afficher_formulaire(request, db, menu, saisie_depuis(menu))


@router.post("/{menu_id}", response_class=HTMLResponse)
def modifier(
    request: Request,
    menu_id: int,
    formulaire: Annotated[FormulaireMenu, Form()],
    db: Session = Depends(get_db),
):
    return enregistrer(request, db, formulaire, menu_ou_404(db, menu_id))


@router.post("/{menu_id}/supprimer")
def supprimer(menu_id: int, db: Session = Depends(get_db)):
    db.delete(menu_ou_404(db, menu_id))
    db.commit()
    return RedirectResponse("/menus", status_code=status.HTTP_303_SEE_OTHER)
