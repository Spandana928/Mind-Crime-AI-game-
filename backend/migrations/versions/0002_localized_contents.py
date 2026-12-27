"""Add localized_contents cache table for multilingual and simplified display content."""

from alembic import op
import sqlalchemy as sa

revision = "0002_localized_contents"
down_revision = "0001_initial_schema"
branch_labels = None
depends_on = None


def upgrade() -> None:
    bind = op.get_bind()
    inspector = sa.inspect(bind)
    if "localized_contents" not in inspector.get_table_names():
        op.create_table(
            "localized_contents",
            sa.Column("id", sa.String(length=64), primary_key=True),
            sa.Column("cache_key", sa.String(length=240), nullable=False, unique=True),
            sa.Column("entity_type", sa.String(length=40), nullable=False),
            sa.Column("entity_id", sa.String(length=120), nullable=False),
            sa.Column("language", sa.String(length=12), nullable=False),
            sa.Column("content_version", sa.Integer(), nullable=False, server_default="1"),
            sa.Column("payload", sa.JSON(), nullable=False),
            sa.Column("updated_at", sa.DateTime(timezone=True), nullable=True),
        )
        op.create_index("ix_localized_contents_cache_key", "localized_contents", ["cache_key"], unique=True)
        op.create_index("ix_localized_contents_entity_type", "localized_contents", ["entity_type"])
        op.create_index("ix_localized_contents_entity_id", "localized_contents", ["entity_id"])
        op.create_index("ix_localized_contents_language", "localized_contents", ["language"])


def downgrade() -> None:
    op.drop_table("localized_contents")
