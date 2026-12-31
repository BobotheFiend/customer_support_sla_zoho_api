from typing import override

from .csv_export_service import CsvExportService
from pathlib import Path

class CsvExportServiceImpl(CsvExportService):

    @override
    def export_summary(self, summary_df, output_path)->str:
        file_path = Path(output_path)
        file_path.parent.mkdir(parents=True, exist_ok=True)
        summary_df.to_csv(file_path, index=False, encoding="utf-8")
        return str(file_path.resolve())
