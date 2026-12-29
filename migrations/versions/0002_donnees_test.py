"""Migration 2 : données de test 100 % FICTIVES (jamais une copie de la production).

Les e-mails finissent par .test : ce domaine est réservé, il n'existe pas sur Internet.
"""
from alembic import op

revision = "0002"
down_revision = "0001"


def upgrade():
    op.execute("""INSERT INTO enseignants (nom, prenom, email, login_sgbd) VALUES
      ('Akakpo','Yao','y.akakpo@unigest.test','ens_akakpo'),
      ('Dossou','Afi','a.dossou@unigest.test','ens_dossou')""")
    op.execute("""INSERT INTO ues (code, intitule, enseignant_id) VALUES
      ('INF301','Sécurité des bases de données',1),
      ('INF302','Génie logiciel avancé',2),
      ('INF305','DevOps',1)""")
    op.execute("""INSERT INTO etudiants
      (matricule, nom, prenom, filiere, email_univ, telephone, date_naissance, num_piece_identite) VALUES
      ('GL24-001','Mensah','Kossi','Génie logiciel','k.mensah@unigest.test','+228 00 00 00 01','2004-03-12','CNI-0000001'),
      ('GL24-002','Agbeko','Ama','Génie logiciel','a.agbeko@unigest.test','+228 00 00 00 02','2003-11-02','CNI-0000002'),
      ('GL24-003','Kpodar','Edem','Génie logiciel','e.kpodar@unigest.test','+228 00 00 00 03','2004-07-25','CNI-0000003')""")
    op.execute("""INSERT INTO inscriptions VALUES
      (1,1,'2026-2027'),(1,2,'2026-2027'),(2,1,'2026-2027'),(2,3,'2026-2027'),(3,2,'2026-2027')""")
    op.execute("""INSERT INTO notes (etudiant_id, ue_id, note, publiee) VALUES
      (1,1,14.5,TRUE),(1,2,12,FALSE),(2,1,9.75,TRUE),(2,3,16,FALSE),(3,2,11,TRUE)""")
    op.execute("""INSERT INTO paiements (etudiant_id, montant, reference) VALUES
      (1,150000,'PAY-2026-0001'),(2,150000,'PAY-2026-0002')""")
