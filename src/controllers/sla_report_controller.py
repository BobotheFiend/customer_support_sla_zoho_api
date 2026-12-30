import csv

class ReportController:
    def __init__(self, repository, service):
        self.repository = repository
        self.service = service

    def create_csv_report(self, output_filename):
        tickets = self.repository.get_closed_tickets()
        agents_lookup = self.repository.get_agents_lookup()

        report_rows = self.service.calculate_technician_metrics(tickets, agents_lookup)

        columns = [
            "technician_id",
            "technician_name",
            "tickets_closed",
            "avg_resolution_hours",
            "sla_breaches",
        ]

        with open(output_filename, mode="w", newline="", encoding="utf-8") as csv_file:
            writer = csv.DictWriter(csv_file, fieldnames=columns)
            writer.writeheader()
            for row in report_rows:
                writer.writerow(row)

        return report_rows
