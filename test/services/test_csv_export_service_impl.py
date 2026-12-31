import pandas as pd
from src.services.csv_export_service_impl import CsvExportServiceImpl


def test_exports_summary_dataframe_to_csv_cleanly(tmp_path):
    # Arrange
    service = CsvExportServiceImpl()
    summary_df = pd.DataFrame([
        {
            "technician_id": "101",
            "technician_name": "Nnamdi Aniakor",
            "tickets_closed": 3,
            "avg_resolution_hours": 13.83,
            "sla_breaches": 0,
        }
    ])
    output_file = tmp_path / "output" / "resolution_by_technician.csv"

    # Act
    saved_path = service.export_summary(summary_df, str(output_file))

    # Assert
    assert output_file.exists()
    assert saved_path == str(output_file.resolve())

    loaded_df = pd.read_csv(output_file, dtype={"technician_id": str})
    assert len(loaded_df) == 1
    assert loaded_df.iloc[0]["technician_id"] == "101"
    assert loaded_df.iloc[0]["technician_name"] == "Nnamdi Aniakor"
    assert loaded_df.iloc[0]["avg_resolution_hours"] == 13.83
