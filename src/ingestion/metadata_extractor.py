from pathlib import Path

from src.models.metadata import Metadata


class MetadataExtractor:

    def __init__(self):
        pass

    def extract(self, pdf_path: Path) -> Metadata:
        """
        Extract metadata from the file path.

        Example:
        data/reports/TCS/TCS_2025.pdf

        Company  -> TCS
        Year     -> 2025
        """

        company = pdf_path.parent.name

        report_name = pdf_path.name

        financial_year = pdf_path.stem.split("_")[-1]

        return Metadata(
            company=company,
            financial_year=financial_year,
            report_name=report_name
        )