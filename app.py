
import os
import json
import time
from dotenv import load_dotenv
from azure.core.credentials import AzureKeyCredential
from azure.ai.documentintelligence import DocumentIntelligenceClient

load_dotenv()

ENDPOINT = os.getenv("DOCUMENTINTELLIGENCE_ENDPOINT")
KEY = os.getenv("DOCUMENTINTELLIGENCE_API_KEY")

if not ENDPOINT or not KEY:
    raise ValueError("Please check your .env file.")

client = DocumentIntelligenceClient(
    endpoint=ENDPOINT,
    credential=AzureKeyCredential(KEY)
)

DOCUMENT_FOLDER = "documents"
OUTPUT_FOLDER = "outputs"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

SUPPORTED_EXTENSIONS = (".pdf", ".jpg", ".jpeg", ".png", ".bmp", ".tiff")

print("=" * 75)
print("        AZURE AI DOCUMENT INTELLIGENCE")
print("=" * 75)

processed = 0
failed = 0

for filename in os.listdir(DOCUMENT_FOLDER):

    if not filename.lower().endswith(SUPPORTED_EXTENSIONS):
        continue

    filepath = os.path.join(DOCUMENT_FOLDER, filename)
    lower = filename.lower()

    if "invoice" in lower:
        model = "prebuilt-invoice"
    elif "receipt" in lower:
        model = "prebuilt-receipt"
    else:
        model = "prebuilt-layout"

    print("\n" + "=" * 75)
    print(f"Processing Document : {filename}")
    print(f"Selected Model      : {model}")
    print("=" * 75)

    start = time.time()

    try:
        with open(filepath, "rb") as f:
            poller = client.begin_analyze_document(model, body=f)

        result = poller.result()

        extracted_fields = {}

        if result.documents:
            print("\nExtracted Fields\n")
            for name, field in result.documents[0].fields.items():
                value = field.content if field.content else "N/A"
                confidence = field.confidence if field.confidence is not None else "N/A"

                extracted_fields[name] = {
                    "value": value,
                    "confidence": confidence
                }

                print(f"{name:30}: {value}")
                print(f"{'Confidence':30}: {confidence}")
                print()

        else:
            print("\nNo structured fields found.")

        print("-" * 75)
        print("OCR TEXT PREVIEW")
        print("-" * 75)

        preview = result.content[:500] if result.content else ""
        print(preview)

        if result.content and len(result.content) > 500:
            print("\n... (truncated)")

        tables = []

        table_count = len(result.tables) if result.tables else 0

        print("\n" + "-" * 75)
        print(f"Tables Found : {table_count}")

        if result.tables:
            for i, table in enumerate(result.tables):
                print(f"\nTable {i+1}")

                table_cells = []

                for cell in table.cells:
                    table_cells.append({
                        "row": cell.row_index,
                        "column": cell.column_index,
                        "text": cell.content
                    })

                tables.append(table_cells)

        summary = {
            "Vendor": extracted_fields.get("VendorName", {}).get("value"),
            "Invoice Number": extracted_fields.get("InvoiceId", {}).get("value"),
            "Invoice Date": extracted_fields.get("InvoiceDate", {}).get("value"),
            "Total": extracted_fields.get("InvoiceTotal", {}).get("value")
        }

        output = {
            "file": filename,
            "model": model,
            "summary": summary,
            "fields": extracted_fields,
            "tables": tables,
            "document_text": result.content
        }

        output_path = os.path.join(
            OUTPUT_FOLDER,
            os.path.splitext(filename)[0] + ".json"
        )

        with open(output_path, "w", encoding="utf-8") as outfile:
            json.dump(output, outfile, indent=4, ensure_ascii=False)

        end = time.time()

        print("\n" + "-" * 75)
        print("SUMMARY")
        print("-" * 75)

        for k, v in summary.items():
            print(f"{k:20}: {v}")

        print("\nDocument Processed Successfully")
        print(f"JSON Saved      : {output_path}")
        print(f"Processing Time : {end-start:.2f} seconds")

        processed += 1

    except Exception as e:
        failed += 1
        print("\nError Processing Document")
        print(e)

print("\n" + "=" * 75)
print("PROCESSING COMPLETED")
print("=" * 75)
print(f"Documents Processed : {processed}")
print(f"Documents Failed    : {failed}")
print(f"JSON Output Folder  : {OUTPUT_FOLDER}")
print("=" * 75)
