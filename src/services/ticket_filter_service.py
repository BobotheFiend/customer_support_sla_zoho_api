from abc import ABC, abstractmethod


class TicketFilterService(ABC):
    @abstractmethod
    def filter_closed_tickets(self, tickets)->list:
        ...