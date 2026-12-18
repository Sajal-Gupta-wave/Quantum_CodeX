<div align="center">

# 🧵 WeaveOps
### AI-Powered Techpack Validation & Production Readiness System

*Turning incomplete buyer techpacks into structured, validated and production-ready specifications — one clarification at a time.*

[![Project](https://img.shields.io/badge/Project-WeaveOps-176B63?style=for-the-badge)](https://github.com/Sajal-Gupta-wave/Quantum_CodeX)
[![Hackathon](https://img.shields.io/badge/Hackathon-HackNorth%3A%20Polar%20Edition-blue?style=for-the-badge)](https://hacknorth.sscsvitc.in/)
[![Domain](https://img.shields.io/badge/Domain-Textile%20Manufacturing-2E6F77?style=for-the-badge)](#)
[![AI](https://img.shields.io/badge/AI-Google%20Gemini-4285F4?style=for-the-badge)](https://ai.google.dev/gemini-api/docs)
[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Frontend](https://img.shields.io/badge/Frontend-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)

**Quantum Codex · Open Innovation · HackNorth: Polar Edition · VIT Chennai · 17–18 December 2026**

[Live Demo](https://weaveops-quantumcodex.streamlit.app/) · [Source Code](https://github.com/Sajal-Gupta-wave/Quantum_CodeX) · [Project Presentation](https://github.com/Sajal-Gupta-wave/Quantum_CodeX/blob/main/WeaveOps_HackNorth_aligned.pptx)

</div>

---

## Table of Contents

1. [Executive Overview](#1-executive-overview)
2. [Team & Project Metadata](#2-team--project-metadata)
3. [Problem Statement & Solution](#3-problem-statement--solution)
4. [Two-Stage Product Architecture](#4-two-stage-product-architecture)
5. [System Architecture & Data Flow](#5-system-architecture--data-flow)
6. [Specification Intelligence & Validation](#6-specification-intelligence--validation)
7. [Production Readiness Assessment](#7-production-readiness-assessment)
8. [Technology Stack](#8-technology-stack)
9. [Repository Structure](#9-repository-structure)
10. [Installation & Execution Guide](#10-installation--execution-guide)
11. [Configuration & Deployment](#11-configuration--deployment)
12. [Testing, Verification & Current Status](#12-testing-verification--current-status)
13. [Scope, Limitations & Responsible AI](#13-scope-limitations--responsible-ai)
14. [Development Roadmap](#14-development-roadmap)
15. [Related Work & References](#15-related-work--references)
16. [Deliverables & Demo](#16-deliverables--demo)

---

## 1. Executive Overview

Textile manufacturing begins with buyer requirements, commonly shared through technical packs (techpacks), PDFs, emails, reference images and other documents.

However, these documents do not always contain every detail required before sampling and production. A techpack may mention a fabric colour without providing its exact colour code, show a logo without specifying its dimensions, or describe a garment without complete measurements, accessories or finishing instructions.

These gaps lead to repeated clarification cycles between buyers, merchandisers, production managers and quality-control teams. If an unclear detail is discovered late, it can contribute to sample rework, approval delays and avoidable production errors.

**WeaveOps** is an AI-powered textile specification intelligence system. Its working first-stage MVP analyses buyer techpack PDFs, extracts production specifications, flags missing or unclear information and provides an order-level production-readiness view.

The product is designed as a two-stage workflow:

- **Stage 1 — Techpack Intelligence (implemented MVP):** document upload, AI-assisted extraction, specification validation, issue flagging, order review and readiness calculation.
- **Stage 2 — Buyer Clarification & Collaboration (planned next stage):** department-wise question assignment, a buyer response portal, recorded confirmations, Google Sheets synchronisation, reminders and escalation.

> **Current implementation status:** Stage 1 is implemented and deployed. Stage 2 is part of the product roadmap and is not represented as a completed feature.

### At a Glance

| Area | Current implementation |
|---|---|
| Input | Buyer techpack PDF with selectable / readable text |
| AI processing | Gemini returns structured candidate values for 13 specification fields |
| Validation | Pydantic schema validation plus a rule for empty values marked as found |
| Review | Order workspace with editable values and confirmation statuses |
| Readiness | Percentage based on critical fields explicitly confirmed or marked not applicable |
| Persistence | SQLite records for orders and extracted specification fields |

### Core Objectives

1. Extract structured manufacturing specifications from buyer techpack PDFs.
2. Identify missing, ambiguous and conflicting information.
3. Present evidence and clarification questions for human review.
4. Track specification values and their current confirmation status.
5. Assess whether critical specifications have been resolved before production review.
6. Extend the workflow to department-wise buyer clarification and traceable response records.

### Product Workflow

Buyer Techpack → PDF Text Extraction → Gemini Specification Extraction → Validation → Issue Review → Human Confirmation → Production Readiness

The planned Stage 2 extends this flow:

Flagged Question → Department Assignment → Buyer Response → Response History → Google Sheets Synchronisation

---

## 2. Team & Project Metadata

| Attribute | Details |
|---|---|
| **Project Name** | WeaveOps |
| **Team Name** | Quantum Codex |
| **Event** | HackNorth: Polar Edition |
| **Track** | Open Innovation |
| **Institution** | Kalaignar Karunanidhi Institute of Technology (KIT) |
| **Domain** | AI / Textile Manufacturing / Workflow Automation |
| **Project Type** | Applied AI — Working Stage 1 MVP |
| **GitHub Repository** | [Sajal-Gupta-wave/Quantum_CodeX](https://github.com/Sajal-Gupta-wave/Quantum_CodeX) |
| **Live Application** | [weaveops-quantumcodex.streamlit.app](https://weaveops-quantumcodex.streamlit.app/) |

### Team Members

| Member | Responsibility |
|---|---|
| **Sajal Gupta** | Team Lead & System Integration |
| **Prasanna D G** | Frontend & Workflow |
| **Abhinav Hari K** | AI Specification Extraction |
| **Arya Manoj** | Validation & Intelligence |
| **Poojana E V** | PDF Processing |

---

## 3. Problem Statement & Solution

### 3.1 The Problem

A textile techpack may include:

- Garment sketches and reference images.
- Fabric type, composition and yarn specifications.
- Fabric colour and colour references.
- Logo placement, dimensions and application method.
- Measurements and size charts.
- Buttons, labels, patches and accessories.
- Washing and finishing instructions.
- Folding, tagging and packaging requirements.

Not all these details are consistently supplied. Some may be absent, vague or contradictory across pages or reference material.

Teams often identify these gaps by manually reading documents and following up through separate conversations. This makes it difficult to see which details are unresolved, who needs to answer them and whether an order is ready for the next production step.

### 3.2 Our Solution

WeaveOps introduces a structured validation layer between buyer documentation and manufacturing review.

Rather than simply summarising a document, the Stage 1 MVP extracts defined specification fields and highlights details that need human attention.

| Conventional Workflow | WeaveOps Approach |
|---|---|
| Manual PDF inspection | AI-assisted specification extraction |
| Manually spotting missing details | Structured field validation |
| Repeated informal clarification | Generated clarification questions |
| Order information spread across documents | Centralised order and specification view |
| Manual readiness checking | Critical-field readiness calculation |

Stage 2 is designed to extend this into a collaborative workflow where questions can be routed to the responsible department and answers can be recorded against the order.

---

## 4. Two-Stage Product Architecture

### 4.1 Stage 1 — AI-Powered Techpack Intelligence

**Status: Implemented MVP**

The current application supports the following workflow:

1. Upload a buyer techpack in PDF format.
2. Extract readable text from the document, retaining page numbers.
3. Send the extracted text to Google Gemini for structured specification extraction.
4. Validate the returned fields using Pydantic models and application rules.
5. Identify fields marked as missing, ambiguous or conflicting.
6. Save the order and extracted specifications in SQLite.
7. Review and edit values and update their confirmation statuses.
8. Calculate production readiness from unresolved critical fields.

### 4.2 The 13 Specification Areas

| No. | Specification | Example information |
|---:|---|---|
| 1 | Fabric Type | Single jersey, pique, fleece |
| 2 | Fabric Composition | 100% cotton, cotton-polyester |
| 3 | Yarn Count | Yarn count / construction |
| 4 | Fabric Colour | Navy blue, black, off-white |
| 5 | Colour Code | Pantone or buyer colour reference |
| 6 | Collar Type | Polo, crew neck, V-neck |
| 7 | Logo Method | Print, embroidery, patch |
| 8 | Logo Size | Width and height |
| 9 | Logo Placement | Left chest, back, sleeve |
| 10 | Measurements | Garment size measurements |
| 11 | Washing & Finishing | Bio wash, enzyme wash, finishing |
| 12 | Accessories | Buttons, labels, tags, patches |
| 13 | Packing Instructions | Folding, polybag, tagging |

These are the extraction fields defined in the current Gemini prompt. The actual information available depends on the contents and readability of the uploaded techpack.

### 4.3 Stage 2 — Buyer Clarification & Department-wise Collaboration

**Status: Planned next development stage — not yet implemented**

Stage 2 addresses what happens after Stage 1 identifies unresolved specifications.

The intended workflow is:

1. Map each flagged specification to the responsible department or stakeholder.
2. Generate a buyer-facing clarification task for the unresolved field.
3. Share an order-specific clarification page with the buyer or responsible department.
4. Allow the recipient to submit an answer or indicate that the field is not applicable.
5. Store the response, status, responsible person and timestamp against the original order.
6. Synchronise the response record to a connected Google Sheet.
7. Track outstanding questions and, in a later iteration, support reminders and escalation.

#### Example Department Mapping

| Specification / Question | Potential responsible department |
|---|---|
| Fabric composition and yarn count | Fabric / Sourcing |
| Logo dimensions and application | Printing / Embroidery |
| Collar construction | Production |
| Measurement confirmation | Merchandising |
| Packing and tagging | Packing / Dispatch |

Department ownership will be configurable; the mapping above is an illustrative workflow.

#### Planned Response Record

| Field | Purpose |
|---|---|
| Order ID | Connects the response to an order |
| Specification | Identifies the unresolved field |
| Department | Indicates the responsible team |
| Assigned owner | Identifies who should respond |
| Clarification question | Records what needs to be answered |
| Buyer response | Stores the submitted answer |
| Status | Tracks pending, answered or confirmed state |
| Timestamp | Records when the response was submitted |

#### Planned Google Sheets Integration

Google Sheets is intended to provide a shareable operational record of clarification activity. WeaveOps will remain the primary application and source of order workflow data; Sheets will act as a synchronised reporting and collaboration view.

**Google Sheets synchronisation is planned and is not part of the current deployed MVP.**

---

## 5. System Architecture & Data Flow

### 5.1 Stage 1 — Implemented Processing Pipeline

```mermaid
flowchart TD
    A["Buyer Techpack PDF"] --> B["Streamlit Upload Interface"]
    B --> C["PyMuPDF Text Extraction"]
    C --> D["Page-wise Text"]
    D --> E["Google Gemini API"]
    E --> F["13 Structured Specification Fields"]
    F --> G["Pydantic Schema Validation"]
    G --> H["Missing / Ambiguous / Conflict Flags"]
    H --> I["SQLite Order & Specification Records"]
    I --> J["Streamlit Order Review"]
    J --> K["Human Value / Status Update"]
    K --> L["Production Readiness Calculation"]
```

### 5.2 Planned Stage 2 Extension

```mermaid
flowchart TD
    A["Unresolved Stage 1 Specifications"] --> B["Clarification Question"]
    B --> C["Department / Owner Assignment"]
    C --> D["Buyer Clarification Portal"]
    D --> E["Buyer or Department Response"]
    E --> F["WeaveOps Database"]
    F --> G["Updated Specification Status"]
    F --> H["Google Sheets Synchronisation"]
    G --> I["Updated Order Readiness"]
```

### 5.3 Core Processing Components

| Component | Responsibility | Current status |
|---|---|---|
| Streamlit Interface | Dashboard, upload and order review | Implemented |
| PDF Text Extraction | Read PDF text page by page | Implemented in current upload flow |
| Gemini Extractor | Extract candidate manufacturing fields | Implemented |
| Pydantic Schema | Validate structure and allowed statuses | Implemented |
| Specification Validator | Correct invalid empty-found values and prepare records | Implemented |
| SQLite Database | Store orders and specification records | Implemented |
| Readiness Engine | Calculate readiness from critical fields | Implemented |
| Buyer Portal | Collect buyer / department answers | Planned |
| Department Assignment | Route questions to responsible teams | Planned |
| Google Sheets Connector | Synchronise clarification records | Planned |
| Reminder & Escalation Engine | Follow up on overdue responses | Planned |

---

## 6. Specification Intelligence & Validation

### 6.1 Structured Specification Record

The application uses a Pydantic model to represent each extracted specification.

Example structure:

```json
{
  "field_name": "fabric_colour",
  "value": "Navy Blue",
  "status": "ambiguous",
  "source_page": 2,
  "evidence": "Dark navy shade",
  "issue": "Exact colour reference not provided",
  "clarification_question": "Please provide the Pantone colour code.",
  "critical": true
}
```

This is an illustrative example of the record structure, not a claim about a specific buyer order.

### 6.2 Current Status Values

The schema supports the following statuses:

| Status | Meaning |
|---|---|
| `found` | A candidate value was extracted from the document |
| `missing` | The required information was not found |
| `ambiguous` | The extracted information needs clarification |
| `conflict` | Conflicting information was identified |
| `confirmed` | A user has explicitly confirmed the value |
| `yet_to_be_confirmed` | Confirmation is still pending |
| `not_applicable` | The field has been explicitly marked not applicable |

A value marked `found` is not automatically the same as a buyer-confirmed value. The current readiness logic counts only critical fields marked `confirmed` or `not_applicable` as resolved.

### 6.3 Validation Flow

```mermaid
flowchart TD
    A["Gemini Extracted Field"] --> B{"Value Present?"}
    B -->|No| C["Missing"]
    B -->|Yes| D["Use Extracted Status"]
    D --> E{"Found With Empty Value?"}
    E -->|Yes| C
    E -->|No| F["Store Structured Specification"]
    C --> G["Review / Clarification Needed"]
    F --> G
```

The current validator uses the Pydantic schema and includes a deterministic safeguard: a field returned as `found` without a value is changed to `missing`.

---

## 7. Production Readiness Assessment

WeaveOps calculates a readiness percentage using the critical specifications stored for an order.

Only critical fields with status `confirmed` or `not_applicable` are counted as resolved.

### Readiness Formula

```
Readiness (%) =
(Resolved critical fields / Total critical fields) × 100
```

Where:

- **Resolved:** status is `confirmed` or `not_applicable`.
- **Unresolved:** any other status for a critical field.

### Current Production Status

| Condition | Application status |
|---|---|
| All critical fields resolved | Ready for Production |
| One or more critical fields unresolved | Pending Clarification |
| No critical fields available | Not Assessed |

This is a decision-support indicator, not an automatic manufacturing approval. Final production decisions remain with the responsible human team.

---

## 8. Technology Stack

| Technology | Purpose |
|---|---|
| **Python** | Core application logic |
| **Streamlit** | Web application and user interface |
| **Google Gemini API** | AI-assisted specification extraction |
| **PyMuPDF** | PDF text extraction |
| **Pydantic** | Structured data modelling and validation |
| **SQLite** | Local order and specification storage |
| **Pandas** | Tabular presentation of extraction results |
| **python-dotenv** | Local environment variable loading |
| **Git & GitHub** | Version control and collaboration |
| **Streamlit Community Cloud** | Hosted application deployment |

---

## 9. Repository Structure

The repository is organised as follows:

```text
Quantum_CodeX/
│
├── app.py                       # Main Streamlit application
├── requirements.txt             # Python dependencies
├── README.md                    # Project documentation
├── .env.example                 # Gemini API key template (add your key locally)
├── .gitignore                   # Excluded files and local secrets
├── test_pdf.py                  # PDF extraction check
│
├── database/
│   └── db.py                    # SQLite database operations
│
├── models/
│   └── schema.py                # Pydantic specification models
│
├── modules/
│   ├── ai_extractor.py          # Gemini-powered extraction
│   ├── pdf_processor.py         # Standalone PDF helper (current app upload flow uses PyMuPDF in app.py)
│   ├── readiness.py             # Order readiness calculation
│   └── validator.py             # Specification validation
│
└── tests/
    └── test_validator.py        # Test file placeholder
```

---

## 10. Installation & Execution Guide

### 10.1 Prerequisites

- Python 3.x
- Git
- A Google Gemini API key

### 10.2 Clone the Repository

```bash
git clone https://github.com/Sajal-Gupta-wave/Quantum_CodeX.git
cd Quantum_CodeX
```

### 10.3 Create and Activate a Virtual Environment

**Windows (Command Prompt):**

```cmd
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 10.4 Install Dependencies

```bash
pip install -r requirements.txt
```

### 10.5 Configure the Gemini API Key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Do not commit the `.env` file or expose API keys in source code, screenshots or public logs.

### 10.6 Run WeaveOps

```bash
streamlit run app.py
```

Streamlit will provide a local URL, usually:

```text
http://localhost:8501
```

---

## 11. Configuration & Deployment

### Local Configuration

The application loads `GEMINI_API_KEY` from the local environment / `.env` configuration. The Gemini extraction module also checks Streamlit secrets when the environment variable is not present. The current extraction model is configured in `modules/ai_extractor.py`; change it there only after verifying that the selected model is available to your API project.

### Streamlit Community Cloud

The current public MVP is deployed using Streamlit Community Cloud.

For a deployment from your own fork:

1. Push the project to GitHub.
2. Create or open the app in Streamlit Community Cloud.
3. Select the repository, branch and `app.py`.
4. Add `GEMINI_API_KEY` in the app's Secrets settings.
5. Deploy and check the application logs if startup fails.

The API key must be stored as a secret and must never be committed to the repository.

**Storage note:** the current application uses a local SQLite database file. On hosted environments, local application storage should not be treated as durable production storage across rebuilds or restarts. A managed database is a future requirement for a multi-user production deployment.

---

## 12. Testing, Verification & Current Status

### 12.1 Implemented and Demonstrable

| Capability | Current status |
|---|---|
| Streamlit application | Implemented and deployed |
| PDF upload | Implemented |
| Text extraction from readable PDFs | Implemented |
| Gemini API integration | Implemented |
| 13-field extraction prompt | Implemented |
| Pydantic structured schema | Implemented |
| Missing / ambiguous / conflict statuses | Supported by extraction schema |
| SQLite order creation and retrieval | Implemented |
| Specification value and status editing | Implemented |
| Critical-field readiness calculation | Implemented |

### 12.2 Known Testing Boundaries

- Text-readable PDFs are the intended input for the current MVP.
- Scanned or image-only PDFs may not provide extractable text; OCR is not currently integrated.
- Extraction quality depends on document clarity and the AI response and must be reviewed by a human.
- No independently measured field-level accuracy percentage is claimed in this README.
- The test file currently present under `tests/` is empty; a complete automated test suite remains future work.
- The current SQLite setup is suitable for a prototype workflow, not a durable multi-user production deployment.

Only measured results from documented test runs should be added as performance claims.

---

## 13. Scope, Limitations & Responsible AI

### Current MVP Scope

The deployed MVP focuses on PDF-based techpack intake, text extraction, AI-assisted specification extraction, validation, order review and readiness calculation.

### Current Limitations

1. **Scanned documents:** OCR is not integrated into the current upload workflow.
2. **Visual understanding:** embedded garment sketches, swatches and images are not yet interpreted by a dedicated vision workflow.
3. **Human verification:** extracted specifications are candidate values and require review.
4. **Buyer collaboration:** department-wise assignment and the buyer response portal are planned Stage 2 features.
5. **Google Sheets:** synchronisation is planned and not currently implemented.
6. **Reminders:** automated 24 / 48-hour reminders and escalation are future features.
7. **Persistence:** the current SQLite database is local application storage and is not a production-grade shared database.

### Data Handling & Demo Safety

- The uploaded PDF is read by the running Streamlit process; the current database stores order names and extracted specification records, not the original PDF file.
- Extracted document text is sent to the configured Google Gemini API for analysis. Do not upload confidential buyer techpacks unless you have permission to process them using that service.
- The deployed demo currently has no application-level sign-in or role-based access control. Treat it as a public prototype and use sample, synthetic or redacted documents rather than sensitive production data.
- SQLite is a local file and is not a secure, shared tenant database. Do not use this deployment for confidential multi-customer operations.

### Responsible AI Principles

- WeaveOps must not invent missing manufacturing specifications.
- AI-generated values are suggestions, not buyer approvals.
- Missing, ambiguous and conflicting information should remain visible for human review.
- The system must not automatically authorise manufacturing.
- Techpacks may contain commercially sensitive buyer and supplier information. Use only documents you are authorised to process.
- API keys and confidential documents must not be committed to a public repository.

---

## 14. Development Roadmap

| Stage | Planned work | Status |
|---|---|---|
| **Stage 1 — Techpack Intelligence** | PDF upload, extraction, validation, issue flags, order review and readiness | Implemented MVP |
| **Stage 2 — Buyer Clarification** | Department mapping, buyer portal, question assignment and response capture | Next development stage |
| **Stage 2 — Record Synchronisation** | Store response history and synchronise records to Google Sheets | Planned |
| **Stage 3 — Workflow Automation** | Owners, deadlines, reminders, escalation and activity timeline | Future |
| **Stage 4 — Scale & Integrations** | Managed cloud database, additional document formats, OCR and workflow integrations | Future |

### Immediate Next Development Milestones

1. Define configurable department-to-specification mapping.
2. Create order-specific buyer clarification pages.
3. Store submitted answers and response history in the database.
4. Integrate Google Sheets API for synchronised records.
5. Add deadlines, reminders and escalation rules.
6. Pilot the workflow with textile merchandisers and refine it using feedback.

---

## 15. Related Work & References

The following documentation and technical resources inform the implementation and planned integrations.

| Ref. | Resource | Relevance to WeaveOps |
|---|---|---|
| [1] | [Google Gemini API Documentation](https://ai.google.dev/gemini-api/docs) | AI-assisted extraction of structured specifications from document text. |
| [2] | [Streamlit Documentation](https://docs.streamlit.io/) | Web application, upload interface, dashboard and deployment. |
| [3] | [PyMuPDF Documentation](https://pymupdf.readthedocs.io/en/latest/) | Reading PDF pages and extracting text. |
| [4] | [Pydantic Documentation](https://docs.pydantic.dev/latest/) | Typed specification models and structured validation. |
| [5] | [Python Documentation](https://docs.python.org/3/) | Core application language and standard library. |
| [6] | [SQLite Documentation](https://www.sqlite.org/docs.html) | Relational storage for orders and specification records in the prototype. |
| [7] | [Pandas Documentation](https://pandas.pydata.org/docs/) | Tabular display of extracted specification results. |
| [8] | [Google Sheets API Documentation](https://developers.google.com/sheets/api) | Reference for the planned Stage 2 spreadsheet synchronisation. |
| [9] | [Streamlit Community Cloud Documentation](https://docs.streamlit.io/deploy/streamlit-community-cloud) | Hosting and secret configuration for the deployed MVP. |

These references document the technologies used or considered. They are not claims of endorsement or partnership.

---

## 16. Deliverables & Demo

### 16.1 Live Application

- **Interactive Stage 1 MVP:** [https://weaveops-quantumcodex.streamlit.app/](https://weaveops-quantumcodex.streamlit.app/)

### 16.2 Source Code

- **GitHub Repository:** [https://github.com/Sajal-Gupta-wave/Quantum_CodeX](https://github.com/Sajal-Gupta-wave/Quantum_CodeX)
- **Main application:** [app.py](https://github.com/Sajal-Gupta-wave/Quantum_CodeX/blob/main/app.py)
- **AI extraction module:** [modules/ai_extractor.py](https://github.com/Sajal-Gupta-wave/Quantum_CodeX/blob/main/modules/ai_extractor.py)
- **Validation module:** [modules/validator.py](https://github.com/Sajal-Gupta-wave/Quantum_CodeX/blob/main/modules/validator.py)
- **Database module:** [database/db.py](https://github.com/Sajal-Gupta-wave/Quantum_CodeX/blob/main/database/db.py)

### 16.3 Project Presentation

- **HackNorth presentation:** [WeaveOps_HackNorth_aligned.pptx](https://github.com/Sajal-Gupta-wave/Quantum_CodeX/blob/main/WeaveOps_HackNorth_aligned.pptx)

### 16.4 Suggested Live Demo Walkthrough

For a short evaluator walkthrough, demonstrate the implemented workflow in this order:

1. Open the live application and navigate to **Upload Techpack**.
2. Enter a clear order name and upload a text-readable sample PDF.
3. Run **Analyse techpack** and show the number of fields analysed, values detected and fields needing review.
4. Open **Order Details** and select the newly created order.
5. Point out the extracted value, source page, evidence, issue and clarification question where available.
6. Edit one field and explicitly set its status to **Confirmed** (only when the sample information supports that decision).
7. Show how the readiness percentage changes when a critical field is confirmed.
8. Close by explaining that buyer portal, department routing, Google Sheets sync and reminders are Stage 2 plans.

Use a sample document with no confidential buyer information. Gemini output can vary by document, so verify the sample before presenting it.

### 16.5 Demonstration Scope

The currently deployed application can demonstrate:

1. Uploading a readable buyer techpack PDF.
2. Extracting structured fields using Gemini.
3. Reviewing the extracted specifications and their issue statuses.
4. Editing specification values and confirmation statuses.
5. Viewing the order's production-readiness calculation.

The department-wise buyer portal, response history, Google Sheets synchronisation and automated reminders are planned Stage 2 deliverables and are not part of the current live demo.

---

<div align="center">

### WeaveOps — From Techpack to Production Clarity.

**Built by Quantum Codex for HackNorth: Polar Edition**

*AI-assisted specification intelligence. Human-confirmed manufacturing decisions.*

</div>
