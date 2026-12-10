from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request, status
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

from app import models  # noqa: F401
from app.database import SessionLocal, init_db
from app.donnees_initiales import charger_allergenes
from app.routers import (
    connexion,
    ingredients,
    menu_du_jour,
    menus,
    notifications,
    pages,
    recettes,
    stocks,
    validations,
)
from app.templating import templates


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
    init_db()
    with SessionLocal() as session:
        charger_allergenes(session)
    yield


app = FastAPI(title="Gestionnaire de menus et de recettes", lifespan=lifespan)
app.mount("/static", StaticFiles(directory=Path(__file__).parent / "static"), name="static")
app.include_router(pages.router)
app.include_router(connexion.router)
app.include_router(ingredients.router)
app.include_router(recettes.router)
app.include_router(stocks.router)
app.include_router(validations.router)
app.include_router(menus.router)
app.include_router(menu_du_jour.router)
app.include_router(notifications.router)


@app.exception_handler(status.HTTP_403_FORBIDDEN)
def acces_refuse(request: Request, _erreur: HTTPException) -> HTMLResponse:
    return templates.TemplateResponse(
        request, "acces-refuse.html", status_code=status.HTTP_403_FORBIDDEN
    )
