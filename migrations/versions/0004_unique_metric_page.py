"""Allow at most one metric per page."""

from alembic import op

revision = "0004"
down_revision = "0003"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_unique_constraint("uq_metric_page", "metric", ["page_id"])


def downgrade() -> None:
    op.drop_constraint("uq_metric_page", "metric", type_="unique")
