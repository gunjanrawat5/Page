import uuid
from typing import TYPE_CHECKING
from sqlalchemy import Integer,UUID,Date,DateTime,Boolean,ForeignKey, func
from sqlalchemy.orm import relationship, Mapped, mapped_column
from app.db.base import Base
from datetime import date,datetime

if TYPE_CHECKING:
    from app.models.habit import Habit


class Cell(Base):
    __tablename__ = "cell"
    id:Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )
    habit_id:Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("habit.id",ondelete="CASCADE"),
        nullable=False,
        index=True
    )
    date:Mapped[date] = mapped_column(
        Date,
        nullable=False
    )
    marked:Mapped[bool] = mapped_column(
        Boolean,
        default=False
    )
    created_at:Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
    updated_at:Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )
    habit:Mapped["Habit"] = relationship(back_populates="cells")
