"""tambah kolom semester

Revision ID: 585a64240f50
Revises: 8a0ecd61f08d
Create Date: 2026-12-08 15:37:39.881991

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '585a64240f50'
down_revision: Union[str, Sequence[str], None] = '8a0ecd61f08d'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.add_column("matkul",
                  sa.Column("semester", sa.Integer(),
                            nullable=True))
    
def downgrade():
    op.drop_column("matkul", "semester")