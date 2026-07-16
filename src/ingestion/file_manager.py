from pathlib import Path
from typing import List


class FileManager:

    def __init__(self, reports_root: str):

        self.reports_root = Path(reports_root)

        if not self.reports_root.exists():
            raise FileNotFoundError(
                f"{self.reports_root} does not exist."
            )

    def get_companies(self) -> List[str]:
        """
        Returns all available company folders.
        """

        companies = []

        for item in self.reports_root.iterdir():

            if item.is_dir():

                companies.append(item.name)

        companies.sort()

        return companies

    def get_company_reports(self, company: str) -> List[Path]:
        """
        Returns all PDF reports for a company.
        """

        company_folder = self.reports_root / company

        if not company_folder.exists():
            raise FileNotFoundError(
                f"Company '{company}' not found."
            )

        pdf_files = list(company_folder.glob("*.pdf"))

        pdf_files.sort()

        return pdf_files

    def validate_company_reports(
        self,
        company: str,
        expected_reports: int = 5
    ) -> bool:
        """
        Checks if the company has the expected number of reports.
        """

        reports = self.get_company_reports(company)

        return len(reports) == expected_reports