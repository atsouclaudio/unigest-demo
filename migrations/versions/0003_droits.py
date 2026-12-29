"""Migration 3 : droits du compte de l'application."""
from alembic import op

revision = "0003"
down_revision = "0002"


def upgrade():
    # ❌ FAILLE : l'application peut tout faire, même supprimer les tables
    op.execute("GRANT ALL PRIVILEGES ON univ_ges.* TO 'app_unigest'@'%'")
