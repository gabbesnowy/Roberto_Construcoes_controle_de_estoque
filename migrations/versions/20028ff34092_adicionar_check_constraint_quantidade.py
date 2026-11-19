"""adicionar check constraint quantidade

Revision ID: 20028ff34092
Revises: 3ea33f62d792
Create Date: 2026-11-19 17:52:23.095740

"""
from collections.abc import Sequence

from alembic import op

# revision identifiers, used by Alembic.
revision: str = '20028ff34092'
down_revision: str | Sequence[str] | None = '3ea33f62d792'
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_check_constraint(
        "chk_quantidade_nao_negativa",
        "produtos",
        "quantidade >= 0",
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_constraint(
        "chk_quantidade_nao_negativa",
        "produtos",
        type_="check",
    )
