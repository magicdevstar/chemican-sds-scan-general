"""add_assistant_log_sds_tag

Revision ID: 346125948789
Revises: 33777e22c30a
Create Date: 2024-03-12 23:05:48.758222

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '346125948789'
down_revision = '4326b883bc712'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "assistant_sds_tag",
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True),
        sa.Column("company_id", sa.String(45), nullable=False, default=""),
        sa.Column("sds_id", sa.String(45), nullable=False, default=""),
        sa.Column("tag_id", sa.Integer(), nullable=False, default=0),
        sa.Column("tag_name", sa.String(45), nullable=False, default=""),
        sa.Column("active", sa.Boolean(), nullable=False, default=False),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(op.f("idx_assistant_sds_tag_sds_id"), "assistant_sds_tag", ["sds_id"], unique=False)
    op.create_index(op.f("idx_assistant_sds_tag_tag_id"), "assistant_sds_tag", ["tag_id"], unique=False)
    pass


def downgrade():
    op.drop_index(op.f("idx_assistant_sds_tag_sds_id"), table_name="assistant_sds_tag")  # Corrected index name and table name here
    op.drop_index(op.f("idx_assistant_sds_tag_tag_id"), table_name="assistant_sds_tag")  # Corrected index name and table name here
    op.drop_table("assistant_sds_tag")
    pass
