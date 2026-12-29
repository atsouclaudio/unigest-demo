"""Tests de sécurité exécutés contre une VRAIE base MySQL."""
import pymysql
import pytest

from app.db import chercher_etudiant, get_conn


@pytest.fixture
def conn():
    c = get_conn()
    yield c
    c.close()


def test_recherche_normale(conn):
    # L'application doit continuer à fonctionner après les correctifs
    assert len(chercher_etudiant(conn, "Mensah")) == 1


def test_injection_sql_bloquee(conn):
    # Cette saisie malveillante ne doit JAMAIS renvoyer tous les étudiants
    assert chercher_etudiant(conn, "' OR '1'='1") == []


def test_application_ne_peut_pas_creer_de_table(conn):
    # Moindre privilège : le compte applicatif doit être refusé par MySQL
    with pytest.raises(pymysql.err.OperationalError):
        with conn.cursor() as cur:
            cur.execute("CREATE TABLE intrus (id INT)")
