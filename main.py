from src.config.zoho_desk_config import load_config
from src.repositories.sla_ticket_repository import ZohoDeskRepository
from src.services.ticket_filter_service_impl import TicketFilterServiceImpl
from src.services.resolution_metrics_service_impl import ResolutionMetricsServiceImpl
from src.services.csv_export_service_impl import CsvExportServiceImpl
from src.controllers.sla_report_controller import ReportController


def main():
    config = load_config()
    repository = ZohoDeskRepository(config)

    controller = ReportController(
        repository=repository,
        filter_service=TicketFilterServiceImpl(),
        metrics_service=ResolutionMetricsServiceImpl(),
        export_service=CsvExportServiceImpl(),
    )

    summary_df, saved_path = controller.run(config["output_csv"])
    print(f"Exported {len(summary_df)} technician row(s) to {saved_path}")
    if not summary_df.empty:
        print("\n" + summary_df.to_string(index=False))


if __name__ == "__main__":
    main()
