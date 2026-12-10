import enum
from datetime import datetime

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base
from app.models.utilisateur import Utilisateur


class TypeNotification(enum.StrEnum):
    STOCK_INSUFFISANT = "STOCK_INSUFFISANT"
    RECETTE_A_VALIDER = "RECETTE_A_VALIDER"
    CYCLE_NON_RESPECTE = "CYCLE_NON_RESPECTE"


class Notification(Base):
    """Message adressé à un utilisateur (S-14, S-20)."""

    __tablename__ = "notifications"

    id: Mapped[int] = mapped_column(primary_key=True)
    utilisateur_id: Mapped[int] = mapped_column(ForeignKey("utilisateurs.id", ondelete="CASCADE"))
    utilisateur: Mapped[Utilisateur] = relationship()
    message: Mapped[str]
    type: Mapped[TypeNotification]
    cree_le: Mapped[datetime] = mapped_column(default=datetime.now)
    lue: Mapped[bool] = mapped_column(default=False)
