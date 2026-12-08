"""tambah kolom deskripsi

Revision ID: f79f3ce12a3f
Revises: 585a64240f50
Create Date: 2026-12-08 15:48:42.597506

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f79f3ce12a3f'
down_revision: Union[str, Sequence[str], None] = '585a64240f50'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade():
    op.add_column("matkul",
                  sa.Column("deskripsi", sa.String(),
                            nullable=True))

def downgrade():
    op.drop_column("matkul", "deskripsi")