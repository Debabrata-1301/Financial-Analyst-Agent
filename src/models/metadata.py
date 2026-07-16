from pydantic import BaseModel


class Metadata(BaseModel):

    company: str

    financial_year: str

    report_name: str