# Rapport de tests -- TicketDesk 0.2.0

Date : 14/12/2026 · Commit testé : `eb805cb` (branche `feature/qualite-tests`) · Environnement : Python 3.12.3, Ubuntu 24.04.5 LTS sous WSL 2 (Windows 11) ; CI : Python 3.13, `ubuntu-latest`.

## Résultats

| Suite             | Tests | Résultat | Durée |
|-------------------|-------|----------|-------|
| unittest (tests/) | 31    | OK       | 0,5 s |
| smoke.sh          | 1     | OK       | 0,6 s |

Détail : `test_tickets` 4 (TP 1) · `test_regles` 19 · `test_api` 5 · `test_stats` 3. Les 11 tests de `tests/ia_candidats.py` sont lancés à la main (pas par la CI).

## Couverture

Total : **100 %** (seuil 90 %), branches comprises. Premier rapport : 77 % (lignes 30, 34-35 et 40 de `app/api.py`, et `app/stats.py` à 0 %) ; complété par `test_corps_invalide`, `test_routes_inconnues` et `tests/test_stats.py`. Seul le bloc `if __name__ == "__main__":` est exclu (`exclude_also`) : il est vérifié par `scripts/smoke.sh`, qui lance réellement l'API.

## Mutation

Score : **8/8** (6/8 avant renforcement).
- M1 (`TITRE_MAX = 79`) survivait : mes tests utilisaient la constante `TITRE_MAX` du code, qui changeait avec le mutant. Ajouté : `test_limites_litterales_de_la_specification` (4, 5, 80, 81 recopiés du README).
- M5 (`en_cours -> ferme` permis) survivait : seules trois transitions interdites étaient testées. Ajouté : `test_table_complete_des_transitions` (4 départs × 5 arrivées, dont `inconnu`).

## Défauts trouvés

| Ticket | Description | Test qui le prouve | Commit de correction |
|--------|-------------|--------------------|----------------------|
| #1042  | `est_en_retard` utilisait `timedelta.seconds`, qui ignore les jours : un ticket ouvert depuis 4 jours pile avait `seconds = 0` et n'était jamais en retard | `test_basse_ouvert_depuis_quatre_jours` (commit `3e89f18`) | `51418c5` |

## Un problème rencontré pendant le TP

Symptôme : `python3 -m unittest -k limites -v` (commande de l'énoncé) affiche `Ran 0 tests` / `NO TESTS RAN`.
Cause : sans `discover -s tests`, unittest cherche les tests à partir de `.` et n'entre pas dans `tests/`, qui n'a pas de `__init__.py`.
Correction : `python3 -m unittest discover -s tests -k limites -v`.
Preuve : `Ran 2 tests … OK` (`test_longueurs_limites_acceptees` et `test_longueurs_limites_refusees`).

## Limites

Ce que ces tests ne prouvent pas encore : le comportement sous charge ou avec plusieurs requêtes simultanées ; la persistance (les tickets sont en mémoire et perdus à l'arrêt) ; l'API exposée hors de `127.0.0.1` (conteneur, séance 04) ; la sécurité (aucune authentification, corps de requête de taille non limitée) ; les fuseaux horaires (`est_en_retard` compare des dates « naïves »).
