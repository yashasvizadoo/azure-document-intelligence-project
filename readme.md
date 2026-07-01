# Azure AI Document Intelligence – Document Processing System

## Project Overview

This project is a Proof of Concept (POC) developed using **Microsoft Azure AI Document Intelligence**. It processes invoices, receipts, and general documents using Azure's prebuilt AI models to extract structured information.

The application analyzes documents, extracts important fields, identifies tables, performs OCR (Optical Character Recognition), and saves the extracted information as JSON files.

---

# Objective

The objective of this project is to demonstrate how Azure AI Document Intelligence can automate document processing by extracting structured information from different document types.

The application can:

- Process multiple documents from a folder
- Automatically select the appropriate prebuilt model
- Extract OCR text
- Extract key document fields
- Extract tables (when available)
- Display confidence scores
- Save extracted results as JSON

---

# Technologies Used

| Technology | Purpose |
|------------|---------|
| Python 3.11 | Programming Language |
| Azure AI Document Intelligence | Document Analysis |
| Azure SDK | Azure Service Integration |
| python-dotenv | Environment Variable Management |
| JSON | Output Format |

---

# Azure Models Used

The project uses the following Azure prebuilt models:

| Model | Purpose |
|-------|---------|
| prebuilt-invoice | Invoice processing |
| prebuilt-receipt | Receipt processing |
| prebuilt-layout | General document layout and OCR |

---

# Project Structure

```
azure-document-intelligence/
│
├── documents/
├── outputs/
├── app.py
├── .env
├── requirements.txt
└── README.md
```

- **documents/** – Input files (PDF, JPG, PNG, etc.)
- **outputs/** – Generated JSON files
- **app.py** – Main application
- **.env** – Azure endpoint and API key
- **requirements.txt** – Python dependencies

---

# Prerequisites

Before running the project, ensure you have:

- Python 3.10 or later
- An Azure AI Document Intelligence resource
- Azure Endpoint
- Azure API Key

---

# Installation

Install the required Python packages:

```bash
pip install -r requirements.txt
```

The required packages are:

- azure-ai-documentintelligence
- azure-core
- python-dotenv

---

# Configuration

Create a `.env` file:

```env
DOCUMENTINTELLIGENCE_ENDPOINT=YOUR_ENDPOINT
DOCUMENTINTELLIGENCE_API_KEY=YOUR_API_KEY
```

Copy the Endpoint and API Key from your Azure Document Intelligence resource.

---

# Running the Application

1. Place the documents inside the `documents` folder.

Supported formats:

- PDF
- JPG
- JPEG
- PNG
- BMP
- TIFF

2. Run the application:

```bash
python app.py
```

The application will:

- Read every supported document
- Select the appropriate Azure model
- Extract document information
- Save the output as JSON in the `outputs` folder

---

# Processing Workflow

```
Input Documents
       │
       ▼
Model Selection
       │
       ▼
Azure AI Document Intelligence
       │
       ▼
Field & Table Extraction
       │
       ▼
JSON Output
```

---

# Information Extracted

Depending on the document type, the application extracts:

- Document text (OCR)
- Vendor name
- Customer name
- Invoice number
- Invoice date
- Total amount
- Purchase order (if available)
- Table data (if available)
- Confidence scores

---

# Output

A separate JSON file is generated for every processed document.

Example:

```
outputs/
├── invoice1.json
├── receipt1.json
├── layout.json
```

Each JSON file contains:

- Document information
- Selected model
- Extracted fields
- Confidence scores
- Tables (if available)
- OCR text

---

# Error Handling

The application checks for:

- Missing environment variables
- Unsupported file formats
- Missing input documents
- Azure authentication errors
- Network or service errors

---


# Conclusion

This project demonstrates the use of Azure AI Document Intelligence for automated document processing. Using Azure's prebuilt models, the application extracts structured information from invoices, receipts, and general documents, reducing manual effort while generating machine-readable JSON output.