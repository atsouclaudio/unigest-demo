# Connexion d'Alembic à MySQL.
# Les migrations utilisent le compte ADMIN ; l'application, elle, n'aura qu'un compte limité.
import os
from alembic import context
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

url = URL.create(
    "mysql+pymysql",
    username="root",
    password=os.environ["DB_ADMIN_PASSWORD"],   # jamais écrit dans le code
    host=os.environ.get("DB_HOST", "127.0.0.1"),
    database="univ_ges",
)

with create_engine(url).connect() as connection:
    context.configure(connection=connection)
    with context.begin_transaction():
        context.run_migrations()
