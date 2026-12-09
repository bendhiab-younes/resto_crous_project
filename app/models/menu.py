from datetime import date

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base
from app.models.recette import Recette, TypePlat


class Menu(Base):
    """Menu d'un jour, dans un cycle de 2 semaines."""

    __tablename__ = "menus"

    id: Mapped[int] = mapped_column(primary_key=True)
    jour: Mapped[date] = mapped_column(unique=True)
    lignes: Mapped[list["LigneMenu"]] = relationship(
        cascade="all, delete-orphan", order_by="LigneMenu.id"
    )

    @property
    def semaine_cycle(self) -> int:
        # Les semaines ISO impaires sont la semaine 1 du cycle, les paires la semaine 2.
        return 1 if self.jour.isocalendar().week % 2 else 2


class LigneMenu(Base):
    __tablename__ = "lignes_menu"

    id: Mapped[int] = mapped_column(primary_key=True)
    menu_id: Mapped[int] = mapped_column(ForeignKey("menus.id", ondelete="CASCADE"))
    recette_id: Mapped[int] = mapped_column(ForeignKey("recettes.id", ondelete="RESTRICT"))
    emplacement: Mapped[TypePlat]
    recette: Mapped[Recette] = relationship()
