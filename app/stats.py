"""TicketDesk : statistiques sur les tickets (données fictives)."""


def compter_par_statut(tickets):
    """Compte les tickets par statut ; ceux qui n'en ont pas sont ignorés."""
    compte = {}
    for ticket in tickets:
        statut = ticket.get("statut")
        if statut is None:
            continue
        compte[statut] = compte.get(statut, 0) + 1
    return compte
