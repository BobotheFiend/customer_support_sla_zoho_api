from typing import override
import pandas as pd

from .resolution_metrics_service import ResolutionMetricsService

class ResolutionMetricsServiceImpl(ResolutionMetricsService):

    @override
    def calculate_summary(self, closed_tickets, agents_lookup):
        columns = [
            "technician_id",
            "technician_name",
            "tickets_closed",
            "avg_resolution_hours",
            "sla_breaches",
        ]

        if not closed_tickets:
            return pd.DataFrame(columns=columns)

        df = pd.DataFrame(closed_tickets)
        df["technician_id"] = df["assigneeId"].astype(str)

        # Parse ISO timestamps and calculate resolution duration in hours
        df["created_dt"] = pd.to_datetime(df["createdTime"], utc=True)
        df["closed_dt"] = pd.to_datetime(df["closedTime"], utc=True)
        df["resolution_hours"] = (
                (df["closed_dt"] - df["created_dt"]).dt.total_seconds() / 3600.0
        ).clip(lower=0.0)

        # Determine SLA breach (isOverDue flag or closed after dueDate)
        is_overdue = df.get("isOverDue", pd.Series(False, index=df.index)).fillna(False).astype(bool)
        if "dueDate" in df.columns:
            due_dt = pd.to_datetime(df["dueDate"], utc=True, errors="coerce")
            is_overdue = is_overdue | (due_dt.notna() & (df["closed_dt"] > due_dt))
        df["sla_breach"] = is_overdue.astype(int)

        # Group by technician and aggregate cleanly
        summary_df = (
            df.groupby("technician_id", as_index=False)
            .agg(
                tickets_closed=("technician_id", "count"),
                avg_resolution_hours=("resolution_hours", "mean"),
                sla_breaches=("sla_breach", "sum"),
            )
        )

        summary_df["avg_resolution_hours"] = summary_df["avg_resolution_hours"].round(2)
        summary_df["technician_name"] = summary_df["technician_id"].map(
            lambda tid: agents_lookup.get(tid, f"Unknown ({tid})")
        )

        return summary_df[columns].sort_values(by="tickets_closed", ascending=False)

