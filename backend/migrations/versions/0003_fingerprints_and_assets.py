"""Add case_fingerprints and generated_assets tables."""

import sqlalchemy as sa
from alembic import context, op

revision = "0003_fingerprints_and_assets"
down_revision = "0002_localized_contents"
branch_labels = None
depends_on = None


def upgrade() -> None:
    existing = set()
    if not context.is_offline_mode():
        existing = set(sa.inspect(op.get_bind()).get_table_names())
    if "case_fingerprints" not in existing:
        op.create_table(
            "case_fingerprints",
            sa.Column("id", sa.String(length=64), primary_key=True),
            sa.Column("case_id", sa.String(length=64), sa.ForeignKey("cases.id", ondelete="CASCADE"), nullable=False, unique=True),
            sa.Column("category", sa.String(length=50), nullable=False),
            sa.Column("normalized_title", sa.String(length=220), nullable=False),
            sa.Column("story_summary", sa.Text(), nullable=True),
            sa.Column("story_hash", sa.String(length=64), nullable=False),
            sa.Column("incident_type", sa.String(length=100), nullable=True),
            sa.Column("location_type", sa.String(length=120), nullable=True),
            sa.Column("motive_type", sa.String(length=120), nullable=True),
            sa.Column("relationship_pattern", sa.String(length=240), nullable=True),
            sa.Column("evidence_pattern", sa.String(length=240), nullable=True),
            sa.Column("solution_pattern", sa.String(length=240), nullable=True),
            sa.Column("created_at", sa.DateTime(timezone=True), nullable=True),
        )
        op.create_index("ix_case_fingerprints_category", "case_fingerprints", ["category"])
        op.create_index("ix_case_fingerprints_story_hash", "case_fingerprints", ["story_hash"])

    if "generated_assets" not in existing:
        op.create_table(
            "generated_assets",
            sa.Column("id", sa.String(length=64), primary_key=True),
            sa.Column("cache_key", sa.String(length=240), nullable=False, unique=True),
            sa.Column("asset_type", sa.String(length=40), nullable=False),
            sa.Column("case_id", sa.String(length=64), nullable=False),
            sa.Column("entity_id", sa.String(length=100), nullable=False),
            sa.Column("asset_url", sa.String(length=500), nullable=False),
            sa.Column("provider", sa.String(length=40), nullable=True),
            sa.Column("prompt_used", sa.Text(), nullable=True),
            sa.Column("created_at", sa.DateTime(timezone=True), nullable=True),
        )
        op.create_index("ix_generated_assets_cache_key", "generated_assets", ["cache_key"], unique=True)
        op.create_index("ix_generated_assets_case_id", "generated_assets", ["case_id"])


def downgrade() -> None:
    op.drop_table("generated_assets")
    op.drop_table("case_fingerprints")
