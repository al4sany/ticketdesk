# Réponses -- TP 1

## A1
`--global` enregistre le réglage pour **tous les dépôts** de mon compte Linux, pas seulement le dépôt courant. Git le range dans le fichier `~/.gitconfig` (ici `/home/etudiant/.gitconfig`). Sans `--global`, le réglage irait dans `.git/config` du dépôt courant et ne vaudrait que pour lui.

## B1
`??` = fichier **non suivi** : il est dans le répertoire de travail mais Git ne le connaît pas encore. `A` = fichier **ajouté** à l'index (zone de préparation, *staging area*) par `git add` : il partira dans le prochain commit. Après `git commit`, le fichier est enregistré dans le **dépôt** (`.git`) et `git status` n'affiche plus rien. Les trois zones : répertoire de travail → index → dépôt.

## B2
`.gitignore` liste les fichiers que Git doit ignorer : fichiers générés (`__pycache__/`, `*.pyc`), environnement virtuel (`.venv/`) et fichiers de secrets. On y met `.env` parce que ce fichier contient en général des mots de passe ou des jetons : il ne doit jamais être versionné ni publié.

## C1
« Fast-forward » veut dire que `main` n'avait pas bougé depuis la création de la branche : Git a simplement avancé le pointeur de `main` jusqu'au dernier commit de la branche, sans créer de commit de fusion. Si `main` avait reçu un autre commit entre-temps (deux historiques qui divergent), Git aurait créé un **commit de fusion** à deux parents (c'est ce qui se passe dans le bonus H1).

## D1
Un commit fait partie de l'historique : même si le fichier est supprimé au commit suivant, l'ancien commit le contient toujours et n'importe qui peut le relire (`git log -p`, `git checkout <commit>`), y compris dans les clones et forks déjà faits. Un secret publié doit être considéré comme compromis : il faut le **révoquer** et en créer un nouveau.

## E1
À compléter après la publication sur GitHub (onglet Actions) : événement déclencheur (`push` sur `main`), machine (`ubuntu-latest`, un runner hébergé par GitHub), durée.

## E2
`permissions: contents: read` donne au jeton du workflow le droit **minimum** : lire le code. C'est le principe du moindre privilège. Avec des droits plus larges (écriture), une action compromise ou un script malveillant pourrait modifier le dépôt, pousser du code, créer des releases ou toucher aux issues.

## F1
Ligne du journal : à compléter après l'exécution rouge sur GitHub (attendu : `AssertionError: 3 != 5` dans `test_haute`).
`git revert` crée un **nouveau** commit qui annule le précédent : l'historique partagé n'est pas réécrit, donc les copies des collègues restent cohérentes et on garde la trace de l'erreur. Supprimer un commit déjà poussé (`reset` + `push --force`) réécrit l'historique et casse les dépôts des autres.

## H1 (bonus)
Conflit provoqué entre `main` et `feature/readme` sur la même ligne du README, résolu en combinant les deux versions (« API REST de suivi des incidents techniques… »), puis `git add README.md` et `git commit --no-edit` : commit de fusion à deux parents visible dans `git log --oneline --graph`.
