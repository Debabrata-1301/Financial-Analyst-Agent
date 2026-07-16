from pathlib import Path

import fitz  # PyMuPDF

from src.models.page import Page
from src.models.report import Report
from src.models.metadata import Metadata



class PDFReader:

    def __init__(self):
        pass

    def read(
        self,
        pdf_path: Path,
        metadata: Metadata
    ) -> Report:

        document = fitz.open(pdf_path)

        pages = []

        for page_number in range(len(document)):

            page = document.load_page(page_number)

            text = page.get_text("text")

            pages.append(

                Page(

                    page_number=page_number + 1,

                    text=text

                )

            )

        report = Report(
            company=metadata.company,
            report_name=metadata.report_name,
            financial_year=metadata.financial_year,
            total_pages=len(document),
            pages=pages
        )

        document.close()

        return report