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
Ligne du journal qui explique l'échec : `AssertionError: 3 != 5` dans `FAIL: test_haute`, puis `FAILED (failures=1)` et `Process completed with exit code 1` (capture `captures/2-rouge.png`).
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
- le nom de la machine (`SILVERBOY` chez moi, `ip-10-0-141-52` sur le runner, un nom généré) ;
- la version de Python (3.12.3 chez moi, 3.13.18 sur le runner, installée par `setup-python`) ;
- l'espace disque (976 563 Mo libres chez moi, taille du disque virtuel de WSL ; 92 352 Mo sur le runner) ;
- `TICKETDESK_ENV` (`dev` chez moi via `.env`, `ci` sur le runner via `env:` dans le workflow) ;
- la clé SSH : présente chez moi (`[OK]`), absente sur le runner (`[AVERT]`, qui ne fait pas échouer le script).
(Capture : `captures/4-healthcheck-ci.png`.)

## F2
Si le script se terminait toujours par `exit 0`, l'étape resterait verte même avec des `[KO]` : la CI ne bloquerait jamais rien et on croirait le poste prêt alors qu'il ne l'est pas. C'est le code de sortie, pas le texte affiché, que la CI lit.

# Réponses -- TP 3

## 01
`ruff==0.17.6` fige la version exacte : tout le monde (mon poste, le binôme, la CI) obtient les mêmes règles et le même résultat. Avec `>=0.17`, une nouvelle version de Ruff pourrait ajouter des règles et faire passer la CI au rouge sans qu'on ait touché au code. `.venv/` ne se versionne jamais : il est lourd, propre à ma machine (chemins, système, version de Python) et se recrée en une commande avec `requirements-dev.txt`.

## A1
Parce qu'une fonction qui appelle `datetime.now()` donne un résultat différent à chaque exécution : impossible d'écrire un test reproductible « pile à l'échéance ». En recevant `maintenant`, la fonction est **déterministe** : le test fixe l'heure (`OUVERT + timedelta(hours=2)`) et obtient toujours le même résultat.

## A2
Pour éviter les effets de bord : l'appelant garde son ticket intact, et un ticket refusé (transition interdite) n'est jamais à moitié modifié. Test : `test_ticket_original_inchange` vérifie qu'après `changer_statut(self.ticket, "en_cours")`, `self.ticket["statut"]` vaut toujours `"ouvert"`.

## A3
Non : `127.0.0.1` est l'adresse de boucle locale, seules les requêtes venant de la machine elle-même arrivent. C'est prudent pour une API sans authentification ni chiffrement. Dans un conteneur (séance 04), `127.0.0.1` désigne le conteneur lui-même : l'hôte ne pourrait pas joindre l'API, il faudra écouter sur `0.0.0.0` et publier le port.

## B1
Classes d'équivalence de `valider_titre` : titre valide (5 à 80 caractères après nettoyage), trop court, trop long, non-chaîne (`None`, `42`, liste), titre qui n'est valide qu'avant nettoyage (`"   HS!   "`). Valeurs limites testées : 0, 4, 5, 80, 81. On teste 4 **et** 5 parce que les bugs se cachent aux frontières : avec `<` à la place de `<=`, 5 serait refusé à tort ; avec un minimum fixé à 4 par erreur, 4 serait accepté à tort. Tester seulement 5 ne verrait que le premier bug.

## B2
En remplaçant `TITRE_MIN - 1` par `TITRE_MIN`, la sortie indique `FAIL: test_longueurs_limites_refusees … (longueur=5)` : `subTest` nomme le cas exact qui échoue et **continue** les autres cas. Une simple boucle s'arrêterait au premier échec, sans dire quelle valeur l'a provoqué.

## B3
`setUp` s'exécute avant **chaque** test et recrée un ticket neuf : chaque test part du même état, indépendamment des autres. Si l'objet était partagé et qu'un test le modifiait, les tests suivants hériteraient de cette modification : ils passeraient ou échoueraient selon l'ordre d'exécution (tests « fragiles »).

## C1
Non, c'est un **test d'intégration** : il fait travailler ensemble le serveur HTTP, le routage, le JSON et les règles métier. Pyramide : à la base `test_regles.py` (unitaires, nombreux, rapides), au milieu `test_api.py` (intégration), au sommet `smoke.sh` (l'application démarrée comme en production, un seul contrôle).

## C2
Le port 0 demande au système un port **libre** : pas de conflit avec une API déjà lancée sur 8000, ni entre deux CI sur la même machine. Vider `api.TICKETS` dans `setUp` rend chaque test indépendant : sinon `test_creer_puis_lister` trouverait les tickets créés par un autre test (id ≠ 1, liste de longueur 2).

## C3
Sans `trap … EXIT`, si `curl` échouait, `set -e` arrêterait le script mais l'API resterait lancée en arrière-plan : le port 8000 resterait occupé et le smoke test suivant échouerait. On vérifie le contenu parce qu'un code 200 ne prouve pas que l'application va bien : l'échec provoqué (`"degrade"`) répondait 200 et le script a bien renvoyé 1.

## D1
Manquaient dans `app/api.py` : ligne 30 (GET sur une route inconnue → 404), lignes 34-35 (POST sur une autre route que `/tickets` → 404), ligne 40 (le corps est du JSON valide mais pas un objet → 400 « Le corps doit être un objet JSON ») ; plus `app/stats.py` entier. Total 77 %, sous le seuil : `coverage report` a renvoyé le code 2.

## D2
Parce qu'aucun test n'importait `app/stats.py` : son code n'a jamais été exécuté. Un test ne peut pas échouer sur du code qu'il ne lance pas. Ne pas avoir d'échec ne veut pas dire que c'est testé.

## D3
Ce n'est pas tricher : ce bloc ne s'exécute que quand on lance le module comme programme (`python3 -m app.api`), jamais quand les tests l'importent ; le compter ferait baisser la mesure sans rien dire sur la qualité des tests. Il reste vérifié par `scripts/smoke.sh`, qui démarre réellement l'API et interroge `/health`.

## E1
- **E722 (except nu)** : `except:` attrape tout, y compris `KeyboardInterrupt` (Ctrl+C) et de vraies erreurs (faute de frappe, `TypeError`) qui seraient masquées.
- **B006 (argument par défaut mutable)** : `statuts=[]` crée **une seule** liste partagée entre tous les appels ; si la fonction la modifiait, les valeurs s'accumuleraient d'un appel à l'autre.
- **E711 (`== None`)** : un objet peut redéfinir `==` et répondre `True` à tort ; `is None` teste l'identité, sans ambiguïté.
(Aussi F401 : imports inutiles `os`, `json`, `datetime` ; F841 : variable `total` jamais utilisée.)

## E2
Parce que les tests sont le filet de sécurité du nettoyage : écrits **avant**, ils capturent le comportement actuel ; s'ils restent verts après le refactor, on a la preuve que rien n'a changé. Écrits après, ils risqueraient de valider un comportement modifié par erreur.

## E3
L'étape « Lint et formatage » échoue (`ruff format --check` signale le fichier, `ruff check` signale E722 directement sur la ligne de la PR grâce à `--output-format=github`), le job `tests` passe au rouge et, avec la protection de `main`, la fusion est bloquée.

## F1
Étapes du job `tests` (9 s) : checkout, setup-python, Installer les outils de qualité, Analyser les scripts Bash, Contrôle de santé du runner, Lint et formatage, Tests et couverture, Smoke test de l'API. La plus longue est « Installer les outils de qualité » (3 s), qui télécharge Ruff et coverage. La CI tourne sur la PR grâce à l'événement `pull_request:` du workflow, indépendant de `push: branches: [main]`.

## F2
Pour que la CI tourne à chaque push et que le relecteur voie le travail avancer : les problèmes sont détectés tôt, et la discussion commence avant que tout soit figé.

## G1
`maintenant - ouvert_le` donne `timedelta(days=4)`. Un `timedelta` se stocke en `days`, `seconds` (0 à 86 399) et `microseconds` : `.days = 4`, `.seconds = 0`, `.total_seconds() = 345600.0`. Le code comparait `.seconds` (0) à 72 × 3600 : les jours entiers étaient ignorés. Comme `.seconds` ne dépasse jamais 86 399 (moins de 24 h), un ticket `basse` (72 h) ou `normale` (24 h) ne pouvait **jamais** être en retard, et un ticket `haute` ou `critique` « redevenait » à l'heure au début de chaque nouveau jour écoulé.

## G2
Tous les tests de la partie B portaient sur un ticket critique et des durées **inférieures à un jour** (1 h 59, 2 h, 2 h 00 min 01 s) : pour elles, `.seconds` est égal à la durée totale. La couverture de 100 % dit que chaque ligne a été exécutée, pas que tous les cas ont été vérifiés. Classe d'équivalence manquante : les durées **d'un jour ou plus**.

## G3
`ecoule.days * 86400 + ecoule.seconds` est correct pour des secondes entières (il ignore seulement les microsecondes), mais ce n'est pas la meilleure correction : on recalcule à la main ce que Python sait faire, avec un risque d'erreur. Comparer deux `timedelta` est plus simple et plus lisible. Modifier la valeur attendue du test reviendrait à « corriger » le test pour qu'il valide le bug : le ticket #1042 resterait vrai en production.

## H1
Ma suite avant : M1 et M5 survivaient (6/8). M1 survivait parce que mes tests de limites utilisaient `TITRE_MAX`, la constante **du code** : le mutant la passe à 79, et le test, qui lit la même constante, teste 79 et 80 au lieu de 80 et 81. M5 survivait parce que seules trois transitions interdites étaient testées, pas `en_cours -> ferme`.

## H2
Oui : `test_a_echeance` affirmait qu'un ticket est en retard **pile à l'échéance** (`assertTrue`). Il échouait contre le code. La spécification du README dit « en retard **strictement après** l'échéance » : c'est le test qui avait tort. Je l'ai corrigé (`assertFalse`) avec un commentaire, sans toucher au code.

## H3
Ma suite : 8/8 ; celle de l'IA : 3/8. L'IA a utilisé les constantes du code (`TITRE_MIN`, `TITRE_MAX`, `DELAIS_HEURES`, `TRANSITIONS`) au lieu de valeurs littérales, donc ses tests changent avec les mutants ; elle n'a testé ni la casse des priorités ni `en_cours -> ferme`, et a utilisé l'horloge réelle (`datetime.now()`). Il lui manquait la **spécification** : elle a testé ce que fait le code, pas ce qu'il doit faire.

## I1
À compléter après la revue par le binôme.

## I2
« Create a merge commit » garde tous les commits de la branche (test rouge `3e89f18` puis correction `51418c5`, etc.) et ajoute un commit de fusion à deux parents : `git log --graph` montre la branche qui se détache de `main` puis la rejoint. « Squash and merge » écraserait tout en un seul commit et ferait disparaître la preuve « test rouge, puis correction ».
