from src.ingestion.file_manager import FileManager
from src.ingestion.metadata_extractor import MetadataExtractor
from src.ingestion.pdf_reader import PDFReader
from src.storage.json_storage import JSONStorage


REPORTS_ROOT = "data/reports"
OUTPUT_ROOT = "data/extracted"


def main():

    print("=" * 80)
    print("🚀 Financial Analyst Agent - Document Ingestion Service")
    print("=" * 80)

    # -------------------------------
    # Initialize Services
    # -------------------------------

    file_manager = FileManager(REPORTS_ROOT)

    metadata_extractor = MetadataExtractor()

    pdf_reader = PDFReader()

    json_storage = JSONStorage(OUTPUT_ROOT)

    # -------------------------------
    # Discover Companies
    # -------------------------------

    companies = file_manager.get_companies()

    if not companies:

        print("❌ No company folders found.")

        return

    print(f"\n📂 Companies Found : {len(companies)}")

    # -------------------------------
    # Process Each Company
    # -------------------------------

    for company in companies:

        print("\n" + "=" * 80)
        print(f"🏢 Processing Company : {company}")
        print("=" * 80)

        reports = file_manager.get_company_reports(company)

        print(f"📑 Reports Found : {len(reports)}\n")

        for report_file in reports:

            print(f"📄 Reading : {report_file.name}")

            # -------------------------------
            # Extract Metadata
            # -------------------------------

            metadata = metadata_extractor.extract(report_file)

            # -------------------------------
            # Read PDF
            # -------------------------------

            report = pdf_reader.read(
                pdf_path=report_file,
                metadata=metadata
            )

            # -------------------------------
            # Save JSON
            # -------------------------------

            output_file = json_storage.save_report(report)

            # -------------------------------
            # Console Output
            # -------------------------------

            print(f"   Company          : {report.company}")
            print(f"   Financial Year   : {report.financial_year}")
            print(f"   Total Pages      : {report.total_pages}")
            print(f"   JSON Saved       : {output_file}")

            if report.pages:

                preview = (
                    report.pages[0]
                    .text[:120]
                    .replace("\n", " ")
                )

                print(f"   Preview          : {preview}...")

            print("-" * 80)

    print("\n" + "=" * 80)
    print("✅ Document Ingestion Completed Successfully")
    print("=" * 80)


if __name__ == "__main__":
    main()