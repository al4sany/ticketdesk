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
