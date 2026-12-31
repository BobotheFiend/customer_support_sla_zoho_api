# Customer Support SLA & Contract Tier Routing (Zoho CRM + Zoho Desk)

An automated customer support routing and SLA reporting solution built with **Zoho CRM**, **Zoho Desk (Deluge)**, and **Python (`pandas`)**. When a support ticket is created in Zoho Desk, a custom Deluge workflow queries Zoho CRM in real time to verify the customer's contract tier and status, automatically routes the ticket to the appropriate technical support team, and provides a layered, interface-driven Python CLI tool to generate technician resolution and SLA breach metrics.

---

## Contributors

* **Nnamdi**
* **Israel**

---

## Architecture Overview

### 1. Zoho Desk & Zoho CRM Automation (`Deluge`)
* **Trigger:** Zoho Desk Workflow Rule (`Automatic Contract Tier Routing`) executing on **Ticket Create** in the **Technical Support** department.
* **Live Verification:** Uses Zoho OAuth connections (`desk_ticket_routing` and `crm_contract_lookup`) to fetch the linked Zoho CRM Account (`Contract_Tier`, `Contract_Status`, and `Contract_End_Date`).
* **Routing & Guardrails:**
  * **Active VIP (`Contract_Status == "Active"`, `Contract_End_Date >= today`):** Updates `cf_customer_contract_tier` to `VIP`, sets `priority` to `Urgent`, and routes to the **VIP Tech Team**.
  * **Active Standard:** Updates `cf_customer_contract_tier` to `Standard` and routes to the **Standard Tech Team**.
  * **Unverified / Expired / Missing Account:** Safely defaults `cf_customer_contract_tier` to `Unverified` without escalating priority or team assignment.
  * **Loop Prevention:** Skips tickets already classified as `VIP` or `Standard` and executes strictly on `Create`.

### 2. Technician Resolution Report (`Python` — Layered Architecture)
```text
customer_support_sla_zoho_api/
├── src/
│   ├── config/
│   │   └── desk_config.py                     # Environment configuration loader
│   ├── repositories/
│   │   └── sla_ticket_repository.py           # Zoho Desk REST API client (pagination & agent lookup)
│   ├── services/
│   │   ├── ticket_filter_service.py           # Abstract interface for ticket filtering
│   │   ├── ticket_filter_service_impl.py      # Filters valid closed tickets
│   │   ├── resolution_metrics_service.py      # Abstract interface for metrics aggregation
│   │   ├── resolution_metrics_service_impl.py # Calculates averages & SLA breaches with pandas
│   │   ├── csv_export_service.py              # Abstract interface for report export
│   │   └── csv_export_service_impl.py         # Exports summary DataFrame to CSV
│   └── controllers/
│       └── sla_report_controller.py           # Orchestrates data fetch, metric aggregation & CSV export
├── test/
│   └── services/
│       ├── test_ticket_filter_service_impl.py
│       ├── test_resolution_metrics_service_impl.py
│       └── test_csv_export_service_impl.py
├── main.py                                    # CLI entry point
├── pyproject.toml                             # Project metadata & dependencies (uv)
├── .env.example                               # Environment variable template
└── README.md
```

---

## Setup & Installation

### Prerequisites
* Python **3.12+**
* [`uv`](https://astral.sh) package manager
* A Zoho Desk organization integrated with Zoho CRM and a Zoho API Console **Self Client** (`Desk.tickets.READ`, `Desk.basic.READ` scopes)

### Clone & Sync Dependencies
```bash
git clone <your-repository-url>
cd customer_support_sla_zoho_api
uv sync
```

---

## Usage

### Run Unit Tests
```bash
uv run python -m pytest -v
```

### Generate Technician Resolution CSV
```bash
uv run --env-file .env main.py
```

This generates `resolution_by_technician.csv` in the project root with the following schema:

| Column | Description |
| :--- | :--- |
| `technician_id` | Zoho Desk Agent ID (`assigneeId`) |
| `technician_name` | Agent full name resolved from `/api/v1/agents` |
| `tickets_closed` | Total closed tickets assigned to the technician |
| `avg_resolution_hours` | Mean duration (`closedTime - createdTime`) in hours |
| `sla_breaches` | Count of closed tickets marked overdue or closed past `dueDate` |

---
