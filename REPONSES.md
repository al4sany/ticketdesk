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
Événement : un `push` sur la branche `main`. Machine : un runner `ubuntu-latest` hébergé par GitHub (machine virtuelle neuve, détruite après le job). Durée du job `tests` : environ 12 secondes (22:20:01 → 22:20:13 le 14/12/2026).

## E2
`permissions: contents: read` donne au jeton du workflow le droit **minimum** : lire le code. C'est le principe du moindre privilège. Avec des droits plus larges (écriture), une action compromise ou un script malveillant pourrait modifier le dépôt, pousser du code, créer des releases ou toucher aux issues.

## F1
Ligne du journal qui explique l'échec : `AssertionError: 3 != 5` dans `FAIL: test_haute`, puis `FAILED (failures=1)` et `Process completed with exit code 1` (à recopier exactement depuis le journal de l'exécution rouge).
`git revert` crée un **nouveau** commit qui annule le précédent : l'historique partagé n'est pas réécrit, donc les copies des collègues restent cohérentes et on garde la trace de l'erreur. Supprimer un commit déjà poussé (`reset` + `push --force`) réécrit l'historique et casse les dépôts des autres.

## H1 (bonus)
Conflit provoqué entre `main` et `feature/readme` sur la même ligne du README, résolu en combinant les deux versions (« API REST de suivi des incidents techniques… »), puis `git add README.md` et `git commit --no-edit` : commit de fusion à deux parents visible dans `git log --oneline --graph`.

# Réponses -- TP 2

## A1
`-rwxr-x---` : `-` = fichier ordinaire ; `rwx` = le propriétaire lit, écrit, exécute ; `r-x` = le groupe lit et exécute ; `---` = les autres n'ont aucun droit. Valeur octale : 7 (4+2+1), 5 (4+1), 0 → **750**.

## A2
Mon umask vaut `0022`. Un fichier est créé au maximum en `666` (pas d'exécution par défaut) ; l'umask retire les droits indiqués : 666 − 022 = **644** (`-rw-r--r--`). On n'obtient pas 666 pour ne pas laisser le groupe et les autres modifier mes fichiers.

## A3
`/etc/passwd` (`-rw-r--r--`) contient les comptes (nom, UID, dossier, shell) dont tous les programmes ont besoin : lisible par tous. `/etc/shadow` (`-rw-r----- root shadow`) contient les empreintes des mots de passe : seuls root et le groupe `shadow` le lisent (`Permission denied` pour moi). `chmod 777` donne tous les droits à tout le monde : on « règle » l'erreur en ouvrant une faille ; il faut plutôt corriger le propriétaire, le groupe ou le droit précis qui manque.

## B1
PID = numéro du processus ; PPID = numéro de son parent. Le PPID de `sleep 300` (580) est le PID de mon shell (579). `[s]leep` évite que `grep` se trouve lui-même : sa propre ligne contient `[s]leep`, qui ne correspond pas au motif « sleep ».

## B2
`kill PID` envoie SIGTERM : le programme peut s'arrêter proprement (fermer ses fichiers, finir une écriture). `kill -9` envoie SIGKILL : arrêt brutal immédiat, impossible à intercepter, avec risque de fichiers corrompus. On commence donc par SIGTERM et on garde `-9` en dernier recours.

## B3
`MA_VAR` est d'abord une simple variable du shell : un processus enfant (`bash -c`) ne la reçoit pas, d'où `[]`. `export` la transforme en variable d'environnement, transmise aux enfants : `[locale]`. Les apostrophes empêchent mon shell de remplacer `$MA_VAR` lui-même : c'est bien le shell enfant qui l'évalue.

## B4
`~/.ssh` est en `drwx------` (700) et `id_ed25519` en `-rw-------` (600) : seul moi y accède ; la clé publique est en 644. Si la clé privée est lisible par d'autres, SSH refuse de l'utiliser (« UNPROTECTED PRIVATE KEY FILE ») : une clé que d'autres peuvent copier n'est plus secrète.

## C1
`-e` : le script s'arrête dès qu'une commande échoue (évite de continuer, par exemple, après un `cd` raté). `-u` : utiliser une variable non définie est une erreur (évite qu'une faute de frappe dans un nom de variable donne une chaîne vide, ex. `rm -rf "$DOSIER/"`). `-o pipefail` : un pipeline échoue si une de ses commandes échoue, pas seulement la dernière (évite qu'un `commande_ratée | grep x` passe pour un succès).

## C2
Avec `2> /dev/null`, la sortie d'erreur disparaît : on ne voit que les `[OK]`, `[AVERT]` et le résultat. Séparer les flux permet de traiter les erreurs à part (les journaliser, les afficher en rouge, les envoyer à une alerte) sans mélanger diagnostic et résultat.

## D1
`VARIABLE=valeur commande` définit la variable **uniquement pour cette commande**. Après, elle n'existe plus dans mon shell : `echo "[$DISQUE_MIN_MO]"` affiche `[]`.

## D2
`((ECHECS++))` est une post-incrémentation : l'expression vaut l'**ancienne** valeur, 0 au premier échec. Une expression arithmétique qui vaut 0 renvoie le code de sortie 1, et `set -e` arrête le script. Résultat : arrêt au premier `[KO]`, sans la ligne « Résultat ». `ECHECS=$((ECHECS + 1))` est une affectation, qui renvoie toujours 0.

## E1
GitHub refuse le push (`! [rejected] main -> main (fetch first)`) parce que le dépôt distant contient un commit que je n'ai pas en local (celui de Moussa) : accepter mon push effacerait son travail. Le message d'indication conseille de faire `git pull` pour intégrer le travail distant avant de pousser de nouveau.

## E2
La partie entre `<<<<<<< HEAD` et `=======` est la mienne : `HEAD` désigne ma branche locale. La partie entre `=======` et `>>>>>>> 67ac977…` vient de Moussa : c'est le commit récupéré depuis `origin/main` (on le retrouve avec `git log origin/main`).

## E3
Le commit de fusion `f4ab54d` a deux parents :
`git show --no-patch --format="%h %p %s" HEAD` → `f4ab54d b521164 67ac977 Merge branch 'main' of github.com:al4sany/ticketdesk` (b521164 = mon commit, 67ac977 = celui de Moussa).

## F1
Lignes qui diffèrent entre mon poste et le runner :
- le nom de la machine (`SILVERBOY` chez moi, un nom généré sur le runner) ;
- la version de Python (3.12.3 chez moi, 3.13 sur le runner, installée par `setup-python`) ;
- l'espace disque (disque Windows partagé chez moi, disque de la machine virtuelle sur le runner) ;
- `TICKETDESK_ENV` (`dev` chez moi via `.env`, `ci` sur le runner via `env:` dans le workflow) ;
- la clé SSH : présente chez moi (`[OK]`), absente sur le runner (`[AVERT]`, qui ne fait pas échouer le script).
(Valeurs exactes du runner : à relever dans l'étape « Contrôle de santé du runner ».)

## F2
Si le script se terminait toujours par `exit 0`, l'étape resterait verte même avec des `[KO]` : la CI ne bloquerait jamais rien et on croirait le poste prêt alors qu'il ne l'est pas. C'est le code de sortie, pas le texte affiché, que la CI lit.
