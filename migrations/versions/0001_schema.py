"""Migration 1 : le schéma UniGest (converti de PostgreSQL vers MySQL 8)."""
from alembic import op

revision = "0001"
down_revision = None          # première migration

# Conversions : serial -> INT AUTO_INCREMENT, boolean -> TINYINT(1),
# timestamptz -> TIMESTAMP, schéma univ_ges -> base univ_ges
TABLES = [
    """CREATE TABLE etudiants (
      id INT AUTO_INCREMENT PRIMARY KEY,
      matricule VARCHAR(12) UNIQUE NOT NULL,
      nom VARCHAR(60) NOT NULL,
      prenom VARCHAR(60) NOT NULL,
      filiere VARCHAR(40) NOT NULL,
      email_univ VARCHAR(120) UNIQUE,
      telephone VARCHAR(20),
      date_naissance DATE,
      num_piece_identite VARCHAR(30)
    )""",
    """CREATE TABLE enseignants (
      id INT AUTO_INCREMENT PRIMARY KEY,
      nom VARCHAR(60) NOT NULL,
      prenom VARCHAR(60) NOT NULL,
      email VARCHAR(120) UNIQUE,
      login_sgbd VARCHAR(32) UNIQUE   -- 32 = longueur maximale d'un compte MySQL
    )""",
    """CREATE TABLE ues (
      id INT AUTO_INCREMENT PRIMARY KEY,
      code VARCHAR(10) UNIQUE NOT NULL,
      intitule VARCHAR(120) NOT NULL,
      enseignant_id INT,
      FOREIGN KEY (enseignant_id) REFERENCES enseignants(id)
    )""",
    """CREATE TABLE inscriptions (
      etudiant_id INT NOT NULL,
      ue_id INT NOT NULL,
      annee VARCHAR(9) NOT NULL,
      PRIMARY KEY (etudiant_id, ue_id, annee),
      FOREIGN KEY (etudiant_id) REFERENCES etudiants(id),
      FOREIGN KEY (ue_id) REFERENCES ues(id)
    )""",
    """CREATE TABLE notes (
      id INT AUTO_INCREMENT PRIMARY KEY,
      etudiant_id INT NOT NULL,
      ue_id INT NOT NULL,
      note DECIMAL(4,2) CHECK (note BETWEEN 0 AND 20),
      publiee BOOLEAN NOT NULL DEFAULT FALSE,
      saisie_le TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
      FOREIGN KEY (etudiant_id) REFERENCES etudiants(id),
      FOREIGN KEY (ue_id) REFERENCES ues(id)
    )""",
    """CREATE TABLE paiements (
      id INT AUTO_INCREMENT PRIMARY KEY,
      etudiant_id INT NOT NULL,
      montant DECIMAL(10,0) NOT NULL CHECK (montant > 0),
      date_paie DATE NOT NULL DEFAULT (CURRENT_DATE),
      reference VARCHAR(30) UNIQUE NOT NULL,
      FOREIGN KEY (etudiant_id) REFERENCES etudiants(id)
    )""",
]


def upgrade():
    for sql in TABLES:
        op.execute(sql)
