import uuid
from typing import TYPE_CHECKING
from sqlalchemy import Integer,String,DateTime,Boolean,ForeignKey, func
from sqlalchemy.orm import relationship, Mapped,mapped_column
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
from app.db.base import Base

if TYPE_CHECKING:
    from app.models.page import Page
    from app.models.cell import Cell


class Habit(Base):
    __tablename__= "habit"
    id:Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )
    page_id:Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("page.id",ondelete="CASCADE"),
        nullable=False,
        index=True
    )
    heading:Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )
    position:Mapped[int] = mapped_column(
        Integer,
        nullable=False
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
    page:Mapped["Page"] = relationship(back_populates="habits")
    cells:Mapped[list["Cell"]] = relationship(
        back_populates="habit",
        cascade="all, delete-orphan",
        passive_deletes=True
    )
