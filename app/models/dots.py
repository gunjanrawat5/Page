import uuid
from typing import TYPE_CHECKING
from datetime import datetime, date
from sqlalchemy import Integer,String,UUID,DateTime,ForeignKey,func, Date, UniqueConstraint
from sqlalchemy.orm import Mapped,mapped_column,relationship
from app.db.base import Base

if TYPE_CHECKING:
    from app.models.metric import Metric


class Dots(Base):
    __tablename__ = "dot"
    __table_args__ = (
        UniqueConstraint("metric_id", "day", name="uq_dot_metric_day"),
    )
    id:Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )
    metric_id:Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("metric.id",ondelete="CASCADE"),
        index=True,
        nullable=False
    )
    day:Mapped[date] = mapped_column(
        Date,
        nullable=False
    )
    value:Mapped[int] = mapped_column(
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
    metric:Mapped["Metric"] = relationship(back_populates="dots")
