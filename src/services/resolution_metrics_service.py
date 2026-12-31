from abc import ABC, abstractmethod


class ResolutionMetricsService(ABC):

    @abstractmethod
    def calculate_summary(self, closed_tickets, agents_lookup)-> list:
        ...