import uuid
from typing import TYPE_CHECKING
from sqlalchemy import Integer,Boolean,DateTime,func, ForeignKey,Date,CheckConstraint,UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base
from sqlalchemy.dialects.postgresql import UUID 
from datetime import date, datetime

if TYPE_CHECKING:
    from app.models.user import User
    from app.models.metric import Metric
    from app.models.habit import Habit


class Page(Base):
    __tablename__ = "page"
    __table_args__ = (
        UniqueConstraint("user_id", "month", name="uq_page_user_month"),
    )
    id:Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )
    user_id:Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id",ondelete="CASCADE"),
        nullable=False,
        index=True
    )
    month:Mapped[date] = mapped_column(
        Date,
        CheckConstraint("EXTRACT(DAY FROM month) = 1", name="ck_page_month_first_day"),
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
    user:Mapped["User"] = relationship(back_populates="pages")
    metric: Mapped["Metric | None"] = relationship(
        back_populates="page",
        cascade="all, delete-orphan",
        passive_deletes=True
    )
    habits:Mapped[list["Habit"]] = relationship(
        back_populates="page",
        cascade="all, delete-orphan",
        passive_deletes=True
    )
