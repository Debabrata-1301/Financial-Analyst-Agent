from typing import List
from pydantic import BaseModel

from src.models.page import Page


class Report(BaseModel):

    company: str

    report_name: str

    financial_year: str

    total_pages: int

    pages: List[Page]