# TicketDesk

API REST de suivi des incidents techniques (projet pédagogique, données fictives).

## Lancer les tests

python3 -m unittest discover -s tests -v

## Prérequis

- Bash, Git et Python 3.10 ou plus
- Variable TICKETDESK_ENV définie (voir `.env.example`)
- Vérifier son poste : `./scripts/healthcheck.sh` doit afficher « poste prêt »
