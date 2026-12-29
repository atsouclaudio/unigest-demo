"""Couche d'accès aux données de UniGest (VERSION VULNÉRABLE)."""
import os
import pymysql

# ❌ FAILLE 1 : mot de passe écrit en dur (valeur fictive pour la démo)
DB_PASSWORD = "xK9mQ2vL8pR4tZ7wN"


def get_conn():
    return pymysql.connect(
        host=os.environ.get("DB_HOST", "127.0.0.1"),
        user="app_unigest",
        password=os.environ.get("DB_PASSWORD", DB_PASSWORD),
        database="univ_ges",
    )


def chercher_etudiant(conn, nom):
    with conn.cursor() as cur:
        # ❌ FAILLE 2 : injection SQL, la saisie est collée dans la requête
        cur.execute(f"SELECT matricule, nom, prenom FROM etudiants WHERE nom = '{nom}'")
        return list(cur.fetchall())
