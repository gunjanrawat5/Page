"""Allow one dot per metric per day."""

from alembic import op

revision = "0003"
down_revision = "0002"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_unique_constraint("uq_dot_metric_day", "dot", ["metric_id", "day"])


def downgrade() -> None:
    op.drop_constraint("uq_dot_metric_day", "dot", type_="unique")
