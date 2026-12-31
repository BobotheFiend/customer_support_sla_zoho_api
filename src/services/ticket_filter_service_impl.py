from typing import override

from .ticket_filter_service import TicketFilterService

class TicketFilterServiceImpl(TicketFilterService):
    @override
    def filter_closed_tickets(self, tickets)->list:
        closed_tickets = []

        for ticket in tickets:
            status = str(ticket.get("status", "")).lower()
            assignee_id = ticket.get("assigneeId")
            created_time = ticket.get("createdTime")
            closed_time = ticket.get("closedTime")

            if status == "closed" and assignee_id and created_time and closed_time:
                closed_tickets.append(ticket)

        return closed_tickets
