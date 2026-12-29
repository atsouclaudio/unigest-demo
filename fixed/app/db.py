"""Couche d'accès aux données de UniGest (VERSION CORRIGÉE)."""
import os
import pymysql


def get_conn():
    return pymysql.connect(
        host=os.environ.get("DB_HOST", "127.0.0.1"),
        user="app_unigest",                      # compte limité, pas root
        password=os.environ["DB_PASSWORD"],      # ✅ le secret vient de l'environnement
        database="univ_ges",
    )


def chercher_etudiant(conn, nom):
    with conn.cursor() as cur:
        # ✅ requête paramétrée : la saisie reste une donnée, jamais du SQL
        cur.execute("SELECT matricule, nom, prenom FROM etudiants WHERE nom = %s", (nom,))
        return list(cur.fetchall())
