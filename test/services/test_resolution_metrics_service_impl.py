from src.services.resolution_metrics_service_impl import ResolutionMetricsServiceImpl


def test_calculates_pandas_averages_and_sla_breaches_per_technician():
    # Arrange
    service = ResolutionMetricsServiceImpl()
    agents = {"101": "Nnamdi Aniakor", "102": "Israel"}
    closed_tickets = [
        {
            "assigneeId": "101",
            "createdTime": "2026-12-30T10:00:00Z",
            "closedTime": "2026-12-30T12:00:00Z",  # 2h (on time)
            "dueDate": "2026-12-30T18:00:00Z",
            "isOverDue": False,
        },
        {
            "assigneeId": "101",
            "createdTime": "2026-12-30T10:00:00Z",
            "closedTime": "2026-12-30T14:00:00Z",  # 4h (late -> breach)
            "dueDate": "2026-12-30T13:00:00Z",
            "isOverDue": False,
        },
        {
            "assigneeId": "102",
            "createdTime": "2026-12-30T08:00:00Z",
            "closedTime": "2026-12-30T09:30:00Z",  # 1.5h (on time)
            "isOverDue": False,
        },
    ]

    # Act
    summary_df = service.calculate_summary(closed_tickets, agents)

    # Assert
    assert len(summary_df) == 2

    nnamdi = summary_df[summary_df["technician_id"] == "101"].iloc[0]
    assert nnamdi["technician_name"] == "Nnamdi Aniakor"
    assert nnamdi["tickets_closed"] == 2
    assert nnamdi["avg_resolution_hours"] == 3.0
    assert nnamdi["sla_breaches"] == 1

    israel = summary_df[summary_df["technician_id"] == "102"].iloc[0]
    assert israel["technician_name"] == "Israel"
    assert israel["tickets_closed"] == 1
    assert israel["avg_resolution_hours"] == 1.5
    assert israel["sla_breaches"] == 0


def test_returns_empty_dataframe_with_schema_when_no_closed_tickets():
    # Arrange
    service = ResolutionMetricsServiceImpl()

    # Act
    summary_df = service.calculate_summary([], {})

    # Assert
    assert summary_df.empty
    assert list(summary_df.columns) == [
        "technician_id",
        "technician_name",
        "tickets_closed",
        "avg_resolution_hours",
        "sla_breaches",
    ]
