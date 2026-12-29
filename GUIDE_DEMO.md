# Guide de démo : UniGest en DevSecOps (≈ 10 min)

## Le projet
UniGest gère les étudiants, enseignants, UE, inscriptions, notes et paiements (base MySQL 8).
Objectif : chaque modification du code ou du schéma est contrôlée automatiquement.

| Étape du pipeline | Question posée | Au départ |
|---|---|---|
| 1. gitleaks | Un secret est-il dans Git ? | rouge |
| 2. Semgrep | Le code permet-il une injection SQL ? | rouge |
| 3. Trivy | Le conteneur tourne-t-il en root ? | rouge |
| 4. Droits | Une migration donne-t-elle trop de droits ? | rouge |
| 5. Données | Les données de test sont-elles fictives ? | vert |
| 6. MySQL | Base jetable créée | vert |
| 7. Alembic | Les migrations s'appliquent-elles ? | vert |
| 8. pytest | L'application résiste-t-elle ? | rouge |

## A. Avant la présentation
Créer un dépôt GitHub **vide et public**. Ouvrir PowerShell dans le dossier qui contient ce fichier.

    git init -b main
    git add .
    git commit -m "UniGest : version initiale"
    git remote add origin https://github.com/VOTRE_COMPTE/unigest.git

## B. Acte 1 : les failles (3 min)
Montrer `app/db.py`, `migrations/versions/0003_droits.py`, `Dockerfile`, puis :

    git push -u origin main

Onglet **Actions** : ouvrir les étapes rouges.
Dire : « Je n'ai lancé aucun test : le push a tout déclenché. »

## C. Acte 2 : les correctifs (3 min)

    Copy-Item fixed\* . -Recurse -Force
    git --no-pager diff
    git commit -am "correctifs de securite"
    git push

Seul gitleaks reste rouge. Dire : « Le secret est encore dans l'historique. Il faut le changer. »

## D. Acte 3 : le vert (1 min)
Le secret est fictif. En vrai, on le change d'abord, puis on documente l'exception.

    $c = git rev-list --max-parents=0 HEAD
    Set-Content -Encoding ascii .gitleaksignore "${c}:app/db.py:generic-api-key:6"
    git add .gitleaksignore
    git commit -m "secret change, exception documentee"
    git push

## E. Acte 4 : la porte de qualité (3 min)
Sur GitHub : **Settings > Branches > Add branch protection rule** (à faire après le premier vert).
- Branch name pattern : `main`
- Cocher **Require a pull request before merging** (mettre 0 approbation si vous êtes seul)
- Cocher **Require status checks to pass before merging** et choisir `secu`
- Cocher **Do not allow bypassing the above settings**

Puis tenter d'introduire une faille :

    git switch -c droit-dangereux
    Add-Content migrations\versions\0003_droits.py '    op.execute("GRANT ALL ON univ_ges.* TO ''app_unigest''@''%''")'
    git commit -am "droit dangereux"
    git push -u origin droit-dangereux

Ouvrir la pull request : les contrôles 4 et 8 sont rouges et le bouton **Merge** est bloqué.
Revenir ensuite : `git switch main`

## F. Projet intégrateur (à compléter avec votre enseignant)
- Livrables : ……
- Grille d'évaluation : ……
- Calendrier : ……

## Questions probables
- **Pourquoi Alembic ?** Le schéma est versionné, relu et rejouable.
- **Pourquoi pas une copie de la production ?** Elle exposerait des données personnelles.
- **Limites ?** Pas de DAST (ZAP), pas d'analyse des dépendances ; le contrôle 4 est une recherche de texte.
- **Le mot de passe du pipeline ?** Tiré au hasard à chaque exécution.
