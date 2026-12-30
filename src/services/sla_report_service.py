from datetime import datetime

class ResolutionReportService:
    def parse_time(self, time_string):
        clean_time = time_string.replace("Z", "+00:00")
        return datetime.fromisoformat(clean_time)

    def calculate_technician_metrics(self, tickets, agents_lookup):
        stats_by_tech = {}

        for ticket in tickets:
            tech_id = ticket.get("assigneeId")
            created_str = ticket.get("createdTime")
            closed_str = ticket.get("closedTime")

            if not tech_id or not created_str or not closed_str:
                continue

            tech_id = str(tech_id)

            if tech_id not in stats_by_tech:
                stats_by_tech[tech_id] = {
                    "tickets_closed": 0,
                    "total_hours": 0.0,
                    "sla_breaches": 0,
                }

            created_time = self.parse_time(created_str)
            closed_time = self.parse_time(closed_str)
            seconds_taken = (closed_time - created_time).total_seconds()
            hours_taken = max(0.0, seconds_taken / 3600.0)

            stats_by_tech[tech_id]["tickets_closed"] += 1
            stats_by_tech[tech_id]["total_hours"] += hours_taken

            missed_sla = bool(ticket.get("isOverDue"))
            due_str = ticket.get("dueDate")
            if not missed_sla and due_str:
                due_time = self.parse_time(due_str)
                if closed_time > due_time:
                    missed_sla = True

            if missed_sla:
                stats_by_tech[tech_id]["sla_breaches"] += 1

        report_rows = []
        for tech_id, stats in stats_by_tech.items():
            count = stats["tickets_closed"]
            avg_hours = round(stats["total_hours"] / count, 2)

            report_rows.append({
                "technician_id": tech_id,
                "technician_name": agents_lookup.get(tech_id, f"Unknown ({tech_id})"),
                "tickets_closed": count,
                "avg_resolution_hours": avg_hours,
                "sla_breaches": stats["sla_breaches"],
            })

        return report_rows
