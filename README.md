<div class="group/writing-block-surface relative isolate w-full min-w-0 overflow-clip rounded-[var(--oai-wb-radius)] [box-shadow:var(--oai-wb-shadow)] [color:var(--oai-wb-text-primary)] [contain:inline-size] [font-family:var(--oai-wb-font-sans)] aD2tvAaq fA0_fZwT z-10 clear-both my-4 [--wb-surface-primary:color-mix(in_srgb,var(--color-surface-elevated-secondary)_86%,var(--color-surface))] [--wb-accent:var(--color-accent)] [--wb-interactive-background:var(--color-background-secondary-ghost-hover)] [--wb-on-accent:var(--color-text-on-accent)] [--wb-selection:var(--color-background-text-selection)] [--wb-font-size:var(--codex-chat-font-size,0.875rem)]" data-oai-writing-block-surface="" data-writing-block-variant="document" data-markdown-copy="rich-block" data-markdown-copy-text="# 🧵 WeaveOps: AI-Powered Techpack Validation &amp; Production Readiness System

### Intelligent Specification Extraction, Automated Clarification &amp; Manufacturing Workflow Management

*Turning incomplete buyer techpacks into structured, validated and production-ready specifications — one clarification at a time.*

![Project Status](https://img.shields.io/badge/Status-MVP%20In%20Development-orange?style=for-the-badge)
![Category](https://img.shields.io/badge/Domain-Manufacturing%20%7C%20Textile-blue?style=for-the-badge)
![AI](https://img.shields.io/badge/AI-Google%20Gemini-4285F4?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&amp;logo=python&amp;logoColor=white)
![Framework](https://img.shields.io/badge/Frontend-Streamlit-FF4B4B?style=for-the-badge&amp;logo=streamlit&amp;logoColor=white)

---

## Table of Contents

1. Executive Overview
2. Team &amp; Project Metadata
3. Problem Statement &amp; Proposed Solution
4. System Architecture &amp; Data Flow
5. Technical Architecture
6. Specification Intelligence &amp; Validation
7. Buyer Clarification Workflow
8. Production Readiness Assessment
9. Technology Stack
10. Repository Structure
11. Installation &amp; Execution Guide
12. Testing &amp; Engineering Verification
13. Scope &amp; Limitations
14. Future Roadmap

---

## 1. Executive Overview

Textile manufacturing begins with buyer requirements, commonly shared through PDF techpacks, emails, reference images and other documents.

However, these documents do not always contain every detail required for production.

A techpack may mention a fabric colour without providing its Pantone reference, show a logo without specifying its dimensions, or describe a garment without providing complete measurements, accessories or finishing instructions.

These missing, ambiguous and conflicting specifications create repeated clarification cycles between buyers, merchandisers, production managers and quality-control teams.

**WeaveOps** is an AI-powered specification intelligence and clarification management system designed to identify these gaps before they become production problems.

The system processes buyer techpacks, extracts available specifications, identifies incomplete or contradictory information, generates targeted clarification questions and tracks the resolution of every specification.

### Core Objectives

1. Extract structured manufacturing specifications from buyer documents.
2. Identify missing, ambiguous and conflicting information.
3. Generate relevant clarification questions.
4. Track confirmation status and responsibility for unresolved fields.
5. Assess whether critical specifications are sufficiently resolved for production review.

### Core Workflow

Buyer Document → AI Extraction → Specification Validation → Clarification → Confirmation Tracking → Production Readiness

---

## 2. Team &amp; Project Metadata

| Attribute | Details |
|---|---|
| Project Name | WeaveOps |
| Team Name | Quantum Codex |
| Institution | Kalaignar Karunanidhi Institute of Technology (KIT) |
| Domain | AI / Manufacturing / Textile Technology |
| Project Type | Applied AI – Working MVP |
| GitHub Repository | https://github.com/Sajal-Gupta-wave/Quantum_CodeX |

### Team Members

| Member | Responsibility |
|---|---|
| Sajal Gupta | Team Lead &amp; System Integration |
| Prasanna D G | PDF Processing |
| Abhinav Hari K | AI Specification Extraction |
| Arya Manoj | Validation &amp; Intelligence |
| Poojana E V | Frontend &amp; Workflow Management |

---

## 3. Problem Statement &amp; Proposed Solution

### The Problem

A typical textile techpack may contain:

- Garment sketches and reference images.
- Fabric composition and yarn specifications.
- Fabric colour and colour references.
- Logo placement, dimensions and application method.
- Measurements and size charts.
- Buttons, labels, patches and accessories.
- Washing and finishing instructions.
- Folding, tagging and packaging requirements.

Not all these details are consistently provided.

The result is a manual clarification process that can delay sampling, increase communication overhead and create avoidable manufacturing errors.

### Our Solution

WeaveOps introduces an intelligent validation layer between buyer documentation and manufacturing execution.

Instead of simply extracting text, it evaluates whether the extracted specifications are sufficiently complete and consistent.

| Conventional Workflow | WeaveOps Workflow |
|---|---|
| Manual document inspection | AI-assisted extraction |
| Manual gap identification | Automated validation |
| Repeated clarification messages | Structured clarification questions |
| Scattered confirmation records | Centralized status tracking |
| Manual readiness assessment | Specification-based readiness indicators |

---

## 4. System Architecture &amp; Data Flow

### 4.1 End-to-End Pipeline

```mermaid
flowchart TD
    A[&quot;Buyer Techpack PDF&quot;] --&gt; B[&quot;Streamlit Upload Interface&quot;]
    B --&gt; C[&quot;PDF Text Extraction&quot;]
    C --&gt; D[&quot;Page-wise Text and Evidence&quot;]
    D --&gt; E[&quot;Gemini AI Extraction&quot;]
    E --&gt; F[&quot;Structured Specifications&quot;]
    F --&gt; G[&quot;Validation Engine&quot;]

    G --&gt; H[&quot;Missing Fields&quot;]
    G --&gt; I[&quot;Ambiguous Fields&quot;]
    G --&gt; J[&quot;Conflicting Fields&quot;]

    H --&gt; K[&quot;Clarification Generator&quot;]
    I --&gt; K
    J --&gt; K

    K --&gt; L[&quot;Buyer / Merchandiser Response&quot;]
    L --&gt; M[&quot;Confirmation Tracking&quot;]
    M --&gt; N[&quot;Production Readiness&quot;]
    N --&gt; O[&quot;Dashboard&quot;]
    O --&gt; P[(&quot;SQLite Database&quot;)]
```

### 4.2 Core Processing Components

| Component | Responsibility |
|---|---|
| Document Upload | Accept buyer techpack PDFs |
| PDF Processor | Extract text while preserving page references |
| AI Extractor | Identify manufacturing specifications |
| Validator | Detect missing, ambiguous and conflicting fields |
| Clarification Engine | Generate questions for unresolved specifications |
| Readiness Engine | Evaluate critical specification completion |
| Database | Persist order and specification information |
| Dashboard | Display analysis and order status |

### 4.3 Information Flow

The original buyer document is the source of truth.

Extracted information retains its source page and supporting text wherever available. AI-generated interpretations are treated as candidates for validation, not automatically accepted manufacturing instructions.

---

## 5. Technical Architecture

### 5.1 PDF Processing

WeaveOps uses PyMuPDF to extract text from uploaded PDF documents.

The extraction module preserves page numbers so that specifications can be traced back to their original document location.

Example output:

```python
[
    {
        &quot;page&quot;: 1,
        &quot;text&quot;: &quot;Product: Men's Polo T-Shirt...&quot;
    },
    {
        &quot;page&quot;: 2,
        &quot;text&quot;: &quot;Fabric: 100% Cotton...&quot;
    }
]
```

**Implementation:** `modules/pdf_processor.py`

### 5.2 AI Specification Extraction

Google Gemini is used to interpret extracted document text and identify relevant manufacturing specifications.

The intended structured output includes:

```json
{
  &quot;fabric_composition&quot;: &quot;100% Cotton&quot;,
  &quot;fabric_colour&quot;: &quot;Navy Blue&quot;,
  &quot;colour_code&quot;: null,
  &quot;logo_method&quot;: &quot;Embroidery&quot;,
  &quot;logo_size&quot;: null,
  &quot;logo_placement&quot;: &quot;Left Chest&quot;,
  &quot;yarn_count&quot;: null,
  &quot;washing_instructions&quot;: null
}
```

Unavailable details should remain null rather than being invented by the AI.

**Implementation:** `modules/ai_extractor.py`

### 5.3 Structured Data Validation

The validation layer evaluates extracted specifications using deterministic rules.

It distinguishes between:

- Missing: A required detail is absent.
- Ambiguous: A detail exists but is insufficiently specific.
- Conflict: Two or more specifications contradict each other.
- Confirmed: A specification has been explicitly verified.
- Yet to be Confirmed: A clarification is still pending.
- Not Applicable: The field has been explicitly marked irrelevant.

**Implementation:** `modules/validator.py`

---

## 6. Specification Intelligence &amp; Validation

### 6.1 Example Validation Record

```json
{
  &quot;field_name&quot;: &quot;fabric_colour&quot;,
  &quot;value&quot;: &quot;Navy Blue&quot;,
  &quot;status&quot;: &quot;ambiguous&quot;,
  &quot;source_page&quot;: 2,
  &quot;evidence&quot;: &quot;Dark navy shade&quot;,
  &quot;issue&quot;: &quot;Exact colour reference not provided&quot;,
  &quot;clarification_question&quot;: &quot;Please provide the Pantone colour code.&quot;
}
```

### 6.2 Example Validation Scenarios

| Specification | Extracted Information | Issue | Clarification |
|---|---|---|---|
| Fabric Colour | Navy Blue | Ambiguous | Provide Pantone code |
| Logo Size | Not mentioned | Missing | Confirm logo dimensions |
| Fabric Composition | 100% Cotton / 60% Cotton, 40% Polyester | Conflict | Confirm final composition |
| Logo Method | Embroidery | Present | Verify dimensions and placement |
| Washing | Not specified | Missing | Confirm wash instructions |

These are illustrative examples of expected system behaviour, not claims that every scenario has already been implemented.

### 6.3 Validation Workflow

```mermaid
flowchart TD
    A[&quot;Extracted Field&quot;] --&gt; B{&quot;Value Available?&quot;}
    B --&gt;|No| C[&quot;MISSING&quot;]
    B --&gt;|Yes| D{&quot;Sufficiently Specific?&quot;}
    D --&gt;|No| E[&quot;AMBIGUOUS&quot;]
    D --&gt;|Yes| F{&quot;Contradiction Found?&quot;}
    F --&gt;|Yes| G[&quot;CONFLICT&quot;]
    F --&gt;|No| H[&quot;Ready for Confirmation&quot;]

    C --&gt; I[&quot;Generate Question&quot;]
    E --&gt; I
    G --&gt; I
    I --&gt; J[&quot;Await Response&quot;]
    J --&gt; K[&quot;Update Field Status&quot;]
```

---

## 7. Buyer Clarification Workflow

Identifying an issue is only the first step.

WeaveOps is designed to organize the clarification process between the relevant stakeholders.

### Intended Clarification Lifecycle

1. Identify an unresolved specification.
2. Generate a targeted clarification question.
3. Assign the question to the appropriate stakeholder.
4. Record the response.
5. Update the specification status.
6. Recalculate production readiness.

### Confirmation Statuses

| Status | Meaning |
|---|---|
| Confirmed | Detail has been verified |
| Yet to be Confirmed | Awaiting clarification |
| Not Applicable | Explicitly marked as irrelevant |
| Missing | Required information is absent |
| Ambiguous | Information needs clarification |
| Conflict | Contradictory information requires resolution |

The system is designed to retain the question, response, owner and deadline associated with unresolved specifications.

---

## 8. Production Readiness Assessment

WeaveOps uses unresolved specification information to provide a production-readiness overview.

A specification marked as missing, ambiguous or conflicting should not silently be treated as confirmed.

### Proposed Readiness Logic

```mermaid
flowchart TD
    A[&quot;Order Specifications&quot;] --&gt; B[&quot;Evaluate Required Fields&quot;]
    B --&gt; C{&quot;Critical Issues Remaining?&quot;}
    C --&gt;|Yes| D[&quot;Clarification Required&quot;]
    D --&gt; E[&quot;Await Buyer Confirmation&quot;]
    E --&gt; B
    C --&gt;|No| F[&quot;Critical Fields Resolved&quot;]
    F --&gt; G[&quot;Ready for Production Review&quot;]
```

The readiness assessment is a decision-support indicator. It does not replace buyer approval, technical review, quality-control checks or factory authorization.

---

## 9. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Streamlit | Interactive frontend |
| Google Gemini API | AI-assisted specification extraction |
| PyMuPDF | PDF text extraction |
| Pydantic | Structured data validation |
| SQLite | Local data persistence |
| python-dotenv | Environment variable management |
| Git &amp; GitHub | Version control and collaboration |

---

## 10. Repository Structure

```text
Quantum_CodeX/
│
├── app.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
│
├── database/
│   └── db.py
│
├── models/
│   └── schema.py
│
├── modules/
│   ├── ai_extractor.py
│   ├── pdf_processor.py
│   ├── readiness.py
│   └── validator.py
│
├── sample_docs/
│
├── tests/
│   └── test_validator.py
│
└── test_pdf.py
```

### Module Responsibilities

| File | Description |
|---|---|
| `app.py` | Main Streamlit application |
| `database/db.py` | Database connection and persistence |
| `models/schema.py` | Structured specification models |
| `modules/ai_extractor.py` | Gemini-based extraction |
| `modules/pdf_processor.py` | PDF text extraction |
| `modules/readiness.py` | Production-readiness evaluation |
| `modules/validator.py` | Specification validation |
| `tests/` | Automated validation tests |

---

## 11. Installation &amp; Execution Guide

### 11.1 Prerequisites

- Python 3.x
- Git
- Google Gemini API key

### 11.2 Clone the Repository

```bash
git clone https://github.com/Sajal-Gupta-wave/Quantum_CodeX.git
cd Quantum_CodeX
```

### 11.3 Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```cmd
venv\Scripts\activate
```

### 11.4 Install Dependencies

```bash
pip install -r requirements.txt
```

### 11.5 Configure Environment Variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

Never commit `.env` or expose API keys in the repository.

### 11.6 Run the Application

```bash
streamlit run app.py
```

---

## 12. Testing &amp; Engineering Verification

Testing is focused on verifying each module independently before integrating the complete workflow.

### Current Verification

- Python virtual environment configured.
- Required packages installed and import-tested.
- PDF extraction module implemented.
- PDF extraction tested using an in-memory sample document.
- Extracted text and page references verified.

### Planned Integration Tests

| Test | Expected Result |
|---|---|
| Upload valid PDF | Document accepted |
| Extract PDF text | Page-wise text returned |
| Extract missing fields | Unavailable fields identified |
| Detect ambiguity | Clarification required |
| Detect conflict | Conflicting values flagged |
| Submit buyer response | Field status updated |
| Evaluate readiness | Unresolved critical fields identified |
| Reload order | Persisted information retrieved |

Only tests actually executed should be marked as passed in future updates.

---

## 13. Scope &amp; Limitations

### Current MVP Scope

WeaveOps is being developed as a working prototype focused on the document-to-validation-to-clarification workflow.

The initial implementation is designed for PDF-based techpacks and structured specification analysis.

### Current Limitations

- Scanned PDFs may require OCR support.
- Complex garment sketches and embedded reference images require additional visual processing.
- AI extraction may require human verification.
- The initial prototype uses a local database.
- Production readiness is an advisory assessment, not manufacturing authorization.
- No formal guarantee of error-free extraction is claimed.

---

## 14. Future Roadmap

| Enhancement | Purpose |
|---|---|
| Image and sketch understanding | Extract information from visual techpack references |
| AI voice clarification | Allow stakeholders to respond through voice |
| Automated reminders | Follow up on pending confirmations |
| Escalation workflow | Notify responsible stakeholders about overdue issues |
| Advanced analytics | Track recurring specification gaps |
| Multi-order dashboard | Manage several buyer orders |
| Cloud database | Enable shared access across manufacturing teams |
| ERP integration | Connect with existing production systems |

---
