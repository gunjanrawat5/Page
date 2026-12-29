import uuid
from typing import TYPE_CHECKING
from datetime import datetime
from sqlalchemy import Integer,String,UUID,DateTime,ForeignKey,func,CheckConstraint,UniqueConstraint
from sqlalchemy.orm import Mapped,mapped_column,relationship
from app.db.base import Base

if TYPE_CHECKING:
    from app.models.page import Page
    from app.models.dots import Dots


class Metric(Base):
    __tablename__ = "metric"
    __table_args__ = (
        UniqueConstraint("page_id", name="uq_metric_page"),
        CheckConstraint("min_value <= max_value", name="ck_metric_value_range"),
    )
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
        String(50),
        nullable=False
    )
    min_value:Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )
    max_value:Mapped[int] = mapped_column(
            Integer,
            nullable=False
    )
    step:Mapped[int] = mapped_column(
            Integer,
            CheckConstraint("step > 0", name="ck_metric_step_positive"),
            nullable=False
    )
    unit:Mapped[str] = mapped_column(
        String(10),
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
    page:Mapped["Page"] = relationship(back_populates="metric")
    dots:Mapped[list["Dots"]] = relationship(
        back_populates="metric",
        cascade="all, delete-orphan",
        passive_deletes=True
    )
