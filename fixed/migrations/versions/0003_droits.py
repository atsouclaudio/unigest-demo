"""Migration 3 : droits du compte de l'application (moindre privilège).

On corrige ce fichier car il n'a jamais été déployé en production.
Une migration déjà déployée ne se modifie pas : on en ajoute une nouvelle.
"""
from alembic import op

revision = "0003"
down_revision = "0002"


def upgrade():
    # ✅ Lecture seulement sur ces tables
    for table in ("etudiants", "ues"):
        op.execute(f"GRANT SELECT ON univ_ges.{table} TO 'app_unigest'@'%'")
    # ✅ Lecture et écriture là où l'application en a vraiment besoin
    for table in ("inscriptions", "notes"):
        op.execute(f"GRANT SELECT, INSERT, UPDATE ON univ_ges.{table} TO 'app_unigest'@'%'")
