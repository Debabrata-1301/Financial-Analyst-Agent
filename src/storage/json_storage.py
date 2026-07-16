from pathlib import Path
import json

from src.models.report import Report


class JSONStorage:

    def __init__(self, output_folder: str):

        self.output_folder = Path(output_folder)

        self.output_folder.mkdir(
            parents=True,
            exist_ok=True
        )

    def save_report(
        self,
        report: Report
    ):

        company_folder = self.output_folder / report.company

        company_folder.mkdir(
            parents=True,
            exist_ok=True
        )

        output_file = (
            company_folder /
            f"{report.report_name.replace('.pdf','.json')}"
        )

        with open(
            output_file,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(

                report.model_dump(),

                f,

                indent=4,

                ensure_ascii=False

            )

        return output_file

    def load_report(
        self,
        company: str,
        report_name: str
    ) -> Report:

        json_file = (
            self.output_folder /
            company /
            report_name.replace(".pdf", ".json")
        )

        with open(
            json_file,
            "r",
            encoding="utf-8"
        ) as f:

            data = json.load(f)

        return Report.model_validate(data)