"""create tag table

Revision ID: 33777e22c30a
Revises: aa7c3b427892
Create Date: 2024-03-08 23:46:09.575224

"""
from alembic import op
import sqlalchemy as sa
from datetime import datetime


# revision identifiers, used by Alembic.
revision = '4326b883bc712'
down_revision = '4326b883bc71'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "tag",
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True),
        sa.Column("name", sa.String(45), nullable=False, default=""),
        sa.Column("company_id", sa.String(45), nullable=False, default=""),
        sa.Column(
            "created_at",
            sa.DateTime(),
            nullable=False,
            server_default=sa.func.now(),
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(),
            nullable=False,
            server_default=sa.func.now(),
        ),
        sa.Column(
            "deleted_at",
            sa.DateTime(),
            nullable=True,
            server_default=None,
        ),
        sa.ForeignKeyConstraint(["company_id"], ["company.uuid"]),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(op.f("idx_tag_name"), "tag", ["name"], unique=True)
    op.create_index(op.f("idx_tag_company_id"), "tag", ["company_id"], unique=False)
    
    pass


def downgrade():
    op.drop_index(op.f("idx_tag_company_id"), table_name="tag")
    op.drop_index(op.f("idx_tag_name"), table_name="tag")
    op.drop_table("tag")

    pass
