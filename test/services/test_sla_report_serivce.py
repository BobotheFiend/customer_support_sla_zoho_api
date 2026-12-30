from src.services.sla_report_service import ResolutionReportService

def test_calculates_average_hours_and_breaches():
    service = ResolutionReportService()

    fake_agents = {"1001": "Nnamdi Aniakor"}
    fake_tickets = [
        {
            "assigneeId": "1001",
            "createdTime": "2026-12-30T10:00:00.000Z",
            "closedTime": "2026-12-30T12:00:00.000Z",
            "dueDate": "2026-12-30T18:00:00.000Z",
            "isOverDue": False,
        },
        {
            "assigneeId": "1001",
            "createdTime": "2026-12-30T10:00:00.000Z",
            "closedTime": "2026-12-30T14:00:00.000Z",
            "dueDate": "2026-12-30T13:00:00.000Z",
            "isOverDue": False,
        },
    ]

    result = service.calculate_technician_metrics(fake_tickets, fake_agents)

    assert len(result) == 1
    assert result[0]["technician_name"] == "Nnamdi Aniakor"
    assert result[0]["tickets_closed"] == 2
    assert result[0]["avg_resolution_hours"] == 3.0
    assert result[0]["sla_breaches"] == 1
