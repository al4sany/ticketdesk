# Usage de l'IA -- TP 1

## Déclaration
- **Outil** : Claude Code (modèle Claude Opus 5.5), agent IA qui exécute des commandes sur mon poste.
- **Usage** : à ma demande, l'agent a installé WSL/Ubuntu, réalisé les parties locales du TP 1 (A, B, C, E, G, H1) et rédigé une première version de `REPONSES.md` et de `PIPELINE.md`.
- **Ce que je vérifie** : je relis chaque commande et chaque réponse, je me les fais expliquer et je dois savoir les refaire et les expliquer seul à l'oral.

## Activité IA (partie G)
**Prompt** : « Propose une architecture CI/CD pour une petite API de tickets. »

**Résumé de la réponse** : dépôt GitHub avec branches protégées ; pipeline GitHub Actions en plusieurs étapes (lint, tests unitaires, build d'une image Docker, scan de vulnérabilités, push vers un registre) ; déploiement automatique sur un cluster Kubernetes managé (staging puis production, avec validation manuelle) ; base PostgreSQL managée ; supervision Prometheus + Grafana et alertes.

**Hypothèses non justifiées et ce que je propose à la place**
| Hypothèse de l'IA | Pourquoi elle n'est pas justifiée | Ma proposition |
|---|---|---|
| Kubernetes managé dans le cloud | trop lourd et payant pour une petite API pédagogique ; pas prévu par le labo | Docker Compose sur une VM du labo (séances 04-05, 07) |
| Base PostgreSQL managée | coût, et le TP utilise des données fictives sans besoin de haute disponibilité | SQLite ou un conteneur PostgreSQL dans Compose |
| Prometheus + Grafana dès le départ | surdimensionné pour quelques requêtes ; à introduire seulement en S09 | journaux structurés et un endpoint de santé d'abord |
| Déploiement automatique en production | aucun environnement réel n'existe ; règle du labo : aucune action sur un système réel sans autorisation | déploiement en laboratoire, avec retour arrière documenté |
| Secrets stockés dans les variables du dépôt sans le préciser | la gestion des secrets n'est pas expliquée | secrets GitHub Actions + jamais de `.env` versionné (S08) |

# Usage de l'IA -- TP 2
- **Outil** : Claude Code (Claude Opus 5.5), à ma demande.
- **Usage** : exécution des parties A à D dans WSL Ubuntu, installation de ShellCheck, création d'une clé SSH ed25519, première rédaction des réponses A1 à D2.
- **À faire par moi** : ajouter une phrase de passe à la clé (`ssh-keygen -p -f ~/.ssh/id_ed25519`), relire et savoir expliquer chaque ligne de `healthcheck.sh`.

## TP 2 · Relecture de rapport.sh
Outil : Claude Code (Claude Opus 5.5). Prompt : « Relis ce script Bash. Liste ses problèmes de robustesse et de sécurité, du plus grave au moins grave, et propose une version corrigée. »

Observation sans IA d'abord : avec `app`, le rapport est écrit **dans `app/`** (fichier non suivi) ; sans argument, `cd` sans paramètre part dans `~` et le rapport y est écrit ; avec `/tmp/mon dossier`, `cd: can't cd to /tmp/mon` ; dans tous les cas le code de sortie est **0** malgré les erreurs, et `[: 2: unexpected operator` s'affiche.

| Suggestion de l'IA | Test effectué | Avant | Après | Gardée ? |
|---|---|---|---|---|
| Retirer `API_TOKEN` du script (secret en dur) | `grep API_TOKEN scripts/rapport.sh` | jeton présent | absent ; un vrai jeton irait dans `.env` (ignoré) ou dans les secrets GitHub Actions | oui |
| Vérifier l'argument et renvoyer 2 sinon | `./scripts/rapport.sh; echo $?` | rapport écrit dans `~`, code 0 | `Usage : …`, code 2 | oui |
| Vérifier que le dossier existe | `./scripts/rapport.sh nexistepas` | `can't cd`, code 0 | `Erreur : dossier introuvable`, code 1 | oui |
| Mettre les variables entre guillemets | `./scripts/rapport.sh "/tmp/mon dossier"` | `cd: can't cd to /tmp/mon` | `tickets.py : 11 lignes` | oui |
| Boucler sur `*.py` au lieu de `$(ls *.py)` | ShellCheck SC2045 | `ls: cannot access '*.py'` | aucun message, dossier sans `.py` géré | oui |
| `#!/usr/bin/env bash` + `[[ … ]]` au lieu de `sh` + `==` | lancer avec un dépôt modifié | `[: 2: unexpected operator` (dash ne connaît pas `==`) | plus d'erreur | oui |
| `set -euo pipefail` | dossier inexistant | le script continue après l'échec de `cd` | arrêt immédiat | oui |
| Ignorer les rapports générés (`rapport-*.txt` dans `.gitignore`) | `git status --short` après exécution | `?? app/rapport-2026-12-14.txt` | plus rien | oui |
| Masquer l'erreur Git avec `git status --porcelain 2> /dev/null` | dossier `/tmp/vide` (pas un dépôt) | — | affichait **« Dépôt propre »** : faux | **non** |

Suggestion contestée : `2> /dev/null` sur `git status` cachait l'erreur `not a git repository` ; la sortie vide était alors prise pour « dépôt propre ». Remplacée par un test `git rev-parse --is-inside-work-tree` qui affiche « Pas un dépôt Git ». De même, ShellCheck (SC2034) propose d'`export`er `API_TOKEN` : ce serait pire, car le jeton passerait à tous les processus enfants ; la bonne réponse est de le sortir du script.

# Usage de l'IA -- TP 3
- **Outil** : Claude Code (Claude Opus 5.5), à ma demande : parties 0 à H réalisées par l'agent dans WSL, puis expliquées.

## TP 3 · Tests proposés par l'IA
Outil : Claude Code (Claude Opus 5.5). Prompt : « Écris des tests unittest pour `valider_titre`, `changer_statut` et `est_en_retard` », avec le code de `app/tickets.py`, sans la spécification.
**Limite honnête** : l'agent qui a écrit ces tests avait déjà lu la spécification ; il a écrit des tests « comme si » il ne l'avait pas. À refaire avec une IA neuve (nouvelle conversation) pour un vrai test à l'aveugle.

| Test proposé | Limite visée ? | Reproductible ? | Conforme à la spécification ? | Gardé ? |
|---|---|---|---|---|
| `test_titre_valide` | non | oui | oui | oui (fichier candidat) |
| `test_espaces_superflus` | non | oui | oui | oui |
| `test_titre_trop_court` / `trop_long` | oui, mais via `TITRE_MIN - 1` / `TITRE_MAX + 1` (constantes du code) | oui | oui, mais suit le code si la constante change | oui |
| `test_titre_non_chaine` | non | oui | oui | oui |
| `test_toutes_les_transitions_valides` | non | oui | non : relit `TRANSITIONS` dans le code, donc valide aussi une transition ajoutée par erreur | oui, mais ne prouve rien |
| `test_transition_invalide`, `test_ferme_est_definitif` | non | oui | oui | oui |
| `test_ticket_recent`, `test_ticket_en_retard` | non | **non** : `datetime.now()` | oui | oui (à réécrire avec une date fixe) |
| `test_a_echeance` | oui | oui | **non** : attendait « en retard » pile à l'échéance | corrigé (`assertFalse`) |

Score de mutation : IA **3/8** · ma suite avant **6/8** · ma suite après **8/8**

Test contesté : `test_a_echeance` affirmait qu'un ticket critique est en retard exactement 2 h après son ouverture. La spécification dit « en retard strictement après l'échéance ». Le test échouait contre le code ; j'ai relu le README, c'est le test qui avait tort : je l'ai corrigé avec un commentaire, sans toucher au code. Gardé tel quel, il aurait poussé à « corriger » le code en `>=` et créé le mutant M4.
