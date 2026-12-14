# TicketDesk

API REST de suivi des incidents techniques (projet pédagogique, données fictives).

## Lancer les tests

python3 -m unittest discover -s tests -v

## Prérequis

- Bash, Git et Python 3.10 minimum
- Variable TICKETDESK_ENV définie (voir `.env.example`)
- Contrôle du poste : `scripts/healthcheck.sh` doit afficher « poste prêt »
