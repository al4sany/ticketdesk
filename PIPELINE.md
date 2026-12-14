# Pipeline de TicketDesk

## Schéma : du commit au déploiement

```
 Développeur                 GitHub                          GitHub Actions (runner ubuntu-latest)
 ───────────                 ──────                          ─────────────────────────────────────
 git commit ──► git push ──► dépôt ticketdesk ──(push sur main
                                                 ou pull request)──► workflow CI (ci.yml)
                                                                        1. checkout du code
                                                                        2. installation de Python 3.13
                                                                        3. tests unitaires (unittest)
                                                                              │
                                                        ┌─────────────────────┴─────────────────────┐
                                                        ▼                                           ▼
                                                  ✅ vert : le code                           ❌ rouge : l'erreur est
                                                  peut être fusionné                          arrêtée avant les utilisateurs
                                                        │                                    (on corrige ou git revert)
                                                        ▼
                                  (plus tard) lint ─► build image Docker ─► scan sécurité ─► staging ─► prod ─► supervision
```

## Ce qui est automatisé aujourd'hui

| Étape | Automatisée aujourd'hui ? | Outil ou séance où on l'ajoutera |
|---|---|---|
| Commit et push | Non : action manuelle du développeur (c'est le déclencheur) | Git (S01-S02) |
| Lint (style, syntaxe) | Non | Ruff dans la CI (S03) |
| Tests unitaires | **Oui** | `unittest` dans GitHub Actions (S01) |
| Build d'une image | Non | Docker / Compose (S04-S05) |
| Scan de sécurité | Non | DevSecOps : scan des dépendances et des secrets (S08) |
| Déploiement staging / prod | Non | Déploiement et rollback (S07) |
| Supervision | Non | Journaux, métriques, observabilité (S09) |
