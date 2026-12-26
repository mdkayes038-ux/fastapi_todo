"""user table add phone column

Revision ID: 57a989a92824
Revises: 
Create Date: 2026-12-24 09:55:05.168931

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '57a989a92824'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('users', sa.Column('phone_number', sa.String(20), nullable=True))
    
    


def downgrade() -> None:
    """Downgrade schema."""
    pass
