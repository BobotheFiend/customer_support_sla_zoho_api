from src.repositories.sla_ticket_repository import ZohoDeskRepository
from src.services.ticket_filter_service import TicketFilterService
from src.services.resolution_metrics_service import ResolutionMetricsService
from src.services.csv_export_service import CsvExportService


class ReportController:
    def __init__(
            self,
            repository: ZohoDeskRepository,
            filter_service: TicketFilterService,
            metrics_service: ResolutionMetricsService,
            export_service: CsvExportService,
    ):
        self.repository = repository
        self.filter_service = filter_service
        self.metrics_service = metrics_service
        self.export_service = export_service

    def run(self, output_filename: str):
        raw_tickets = self.repository.get_closed_tickets()
        agents_lookup = self.repository.get_agents_lookup()

        closed_tickets = self.filter_service.filter_closed_tickets(raw_tickets)
        summary_df = self.metrics_service.calculate_summary(closed_tickets, agents_lookup)
        saved_path = self.export_service.export_summary(summary_df, output_filename)

        return summary_df, saved_path
