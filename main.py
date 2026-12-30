from src.config.zoho_desk_config import load_config
from src.repositories.sla_ticket_repository import ZohoDeskRepository
from src.services.sla_report_service import ResolutionReportService
from src.controllers.sla_report_controller import ReportController

def main():
    config = load_config()
    repository = ZohoDeskRepository(config)
    service = ResolutionReportService()
    controller = ReportController(repository, service)

    rows = controller.create_csv_report(config["output_csv"])
    print(f"Done! Saved {len(rows)} technician row(s) to {config['output_csv']}.")

if __name__ == "__main__":
    main()

