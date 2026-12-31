from src.services.ticket_filter_service_impl import TicketFilterServiceImpl


def test_keeps_only_closed_tickets_with_assignee_and_timestamps():
    # Arrange
    service = TicketFilterServiceImpl()
    tickets = [
        {
            "id": "1",
            "status": "Closed",
            "assigneeId": "101",
            "createdTime": "2026-12-30T10:00:00Z",
            "closedTime": "2026-12-30T12:00:00Z",
        },
        {
            "id": "2",
            "status": "Open",
            "assigneeId": "101",
            "createdTime": "2026-12-30T10:00:00Z",
            "closedTime": "2026-12-30T12:00:00Z",
        },
        {
            "id": "3",
            "status": "Closed",
            "assigneeId": None,
            "createdTime": "2026-12-30T10:00:00Z",
            "closedTime": "2026-12-30T12:00:00Z",
        },
        {
            "id": "4",
            "status": "Closed",
            "assigneeId": "101",
            "createdTime": "2026-12-30T10:00:00Z",
            "closedTime": None,
        },
    ]

    # Act
    result = service.filter_closed_tickets(tickets)

    # Assert
    assert len(result) == 1
    assert result[0]["id"] == "1"


def test_returns_empty_list_when_given_no_tickets():
    # Arrange
    service = TicketFilterServiceImpl()

    # Act
    result = service.filter_closed_tickets([])

    # Assert
    assert result == []
