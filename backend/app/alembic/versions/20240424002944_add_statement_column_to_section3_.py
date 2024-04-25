"""add_statement_column_to_section3_material

Revision ID: 3048de85d5e3
Revises: 62f96b70c03e
Create Date: 2024-04-24 00:29:44.934841

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '3048de85d5e3'
down_revision = '62f96b70c03e'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "sds_section3_material",
        sa.Column(
            "is_statement",
            sa.Boolean(),
            nullable=False,
            default=True,
        ),
    )
    pass


def downgrade():
    pass
