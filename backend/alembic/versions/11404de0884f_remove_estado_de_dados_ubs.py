"""remove_estado_de_dados_ubs

Revision ID: 11404de0884f
Revises: b7c3e1d94a52
Create Date: 2026-12-23 19:35:12.447598

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '11404de0884f'
down_revision: Union[str, Sequence[str], None] = 'b7c3e1d94a52'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.execute('ALTER TABLE "Dados_UBS" DROP COLUMN IF EXISTS estado')


def downgrade() -> None:
    """Downgrade schema."""
    op.add_column(
        "Dados_UBS",
        sa.Column("estado", sa.String(), nullable=False, server_default="Ceará"),
    )
