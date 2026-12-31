from abc import ABC, abstractmethod

class CsvExportService(ABC):

    @abstractmethod
    def export_summary(self, summary_df, output_path)->str:
        ...