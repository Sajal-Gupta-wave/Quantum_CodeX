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

## Project Vision

**WeaveOps aims to make manufacturing specifications clearer before manufacturing begins.**

By combining document intelligence, structured validation and organized stakeholder communication, the system aims to reduce avoidable clarification cycles and improve visibility across the textile production workflow.

---

*Built by Team Quantum Codex | KIT – Coimbatore*" data-testid="chatgpt-writing-block" style="--oai-wb-spacing: var(--spacing,0.25rem); --oai-wb-text-primary: var(--wb-text-primary,var(--color-token-text-primary,var(--text-primary,#0d0d0d))); --oai-wb-text-secondary: var(--wb-text-secondary,var(--color-token-text-secondary,var(--text-secondary,#5d5d5d))); --oai-wb-text-tertiary: var(--wb-text-tertiary,var(--color-token-text-tertiary,var(--text-tertiary,#8f8f8f))); --oai-wb-surface-primary: var(--wb-surface-primary,var(--color-token-main-surface-primary,var(--main-surface-primary,#fff))); --oai-wb-surface-secondary: var(--wb-surface-secondary,var(--color-token-bg-tertiary,var(--main-surface-secondary,#f5f5f5))); --oai-wb-interactive-secondary-hover: var(--wb-interactive-secondary-hover,var(--color-token-interactive-bg-secondary-hover,var(--oai-wb-surface-secondary))); --oai-wb-border: var(--wb-border,var(--color-token-border,var(--border-light,rgb(0 0 0/8%)))); --oai-wb-border-hover: var(--wb-border-hover,var(--color-token-border-default,var(--border-medium,rgb(0 0 0/12%)))); --oai-wb-divider: var(--wb-divider,var(--color-token-border-light,var(--border-light,rgb(0 0 0/5%)))); --oai-wb-focus: var(--wb-focus,var(--color-token-focus-border,var(--border-strong,#5b9dd9))); --oai-wb-control-border: var(--wb-control-border,var(--interactive-border-focus,var(--oai-wb-focus))); --oai-wb-entity-accent: var(--wb-entity-accent,var(--theme-entity-accent,var(--oai-wb-accent))); --oai-wb-accent: var(--wb-accent,var(--interactive-label-accent-default,#0285ff)); --oai-wb-on-accent: var(--wb-on-accent,var(--bg-primary,#fff)); --oai-wb-interactive-background: var(--wb-interactive-background,var(--interactive-bg-accent-default,color-mix(in srgb,#0285ff 12%,transparent))); --oai-wb-selection: var(--wb-selection,var(--theme-user-selection-bg,var(--selection,#93c5fd))); --oai-wb-radius: var(--wb-radius,1.5rem); --oai-wb-radius-sm: var(--wb-radius-sm,0.5rem); --oai-wb-shadow: var(--wb-shadow,0 4px 80px rgb(0 0 0/2%)); --oai-wb-shadow-lg: var(--wb-shadow-lg,0 10px 30px rgb(0 0 0/12%)); --oai-wb-font-sans: var(--wb-font-sans,var(--font-sans,sans-serif)); --oai-wb-font-mono: var(--wb-font-mono,var(--font-mono,monospace)); --oai-wb-font-size: var(--wb-font-size,0.875rem); --oai-wb-shimmer-dark-contrast: var(--wb-shimmer-dark-contrast,var(--oai-wb-text-tertiary)); --oai-wb-shimmer-dark-secondary: var(--wb-shimmer-dark-secondary,var(--oai-wb-text-tertiary));"><div aria-hidden="true" class="pointer-events-none absolute inset-0 rounded-[inherit] z-[-1] [background:var(--oai-wb-surface-primary)]"></div><div class="relative z-[1]"><header class="flex min-w-0 select-none items-center gap-[calc(var(--oai-wb-spacing)*2)] px-[calc(var(--oai-wb-spacing)*4)] py-[calc(var(--oai-wb-spacing)*2.5)] rXCNwJqc sticky z-10 pe-2 pt-2 pb-2 [--wb-font-size:var(--text-sm)] !ps-0 !pe-2 !py-2" style="--oai-wb-spacing: var(--spacing,0.25rem); --oai-wb-text-primary: var(--wb-text-primary,var(--color-token-text-primary,var(--text-primary,#0d0d0d))); --oai-wb-text-secondary: var(--wb-text-secondary,var(--color-token-text-secondary,var(--text-secondary,#5d5d5d))); --oai-wb-text-tertiary: var(--wb-text-tertiary,var(--color-token-text-tertiary,var(--text-tertiary,#8f8f8f))); --oai-wb-surface-primary: var(--wb-surface-primary,var(--color-token-main-surface-primary,var(--main-surface-primary,#fff))); --oai-wb-surface-secondary: var(--wb-surface-secondary,var(--color-token-bg-tertiary,var(--main-surface-secondary,#f5f5f5))); --oai-wb-interactive-secondary-hover: var(--wb-interactive-secondary-hover,var(--color-token-interactive-bg-secondary-hover,var(--oai-wb-surface-secondary))); --oai-wb-border: var(--wb-border,var(--color-token-border,var(--border-light,rgb(0 0 0/8%)))); --oai-wb-border-hover: var(--wb-border-hover,var(--color-token-border-default,var(--border-medium,rgb(0 0 0/12%)))); --oai-wb-divider: var(--wb-divider,var(--color-token-border-light,var(--border-light,rgb(0 0 0/5%)))); --oai-wb-focus: var(--wb-focus,var(--color-token-focus-border,var(--border-strong,#5b9dd9))); --oai-wb-control-border: var(--wb-control-border,var(--interactive-border-focus,var(--oai-wb-focus))); --oai-wb-entity-accent: var(--wb-entity-accent,var(--theme-entity-accent,var(--oai-wb-accent))); --oai-wb-accent: var(--wb-accent,var(--interactive-label-accent-default,#0285ff)); --oai-wb-on-accent: var(--wb-on-accent,var(--bg-primary,#fff)); --oai-wb-interactive-background: var(--wb-interactive-background,var(--interactive-bg-accent-default,color-mix(in srgb,#0285ff 12%,transparent))); --oai-wb-selection: var(--wb-selection,var(--theme-user-selection-bg,var(--selection,#93c5fd))); --oai-wb-radius: var(--wb-radius,1.5rem); --oai-wb-radius-sm: var(--wb-radius-sm,0.5rem); --oai-wb-shadow: var(--wb-shadow,0 4px 80px rgb(0 0 0/2%)); --oai-wb-shadow-lg: var(--wb-shadow-lg,0 10px 30px rgb(0 0 0/12%)); --oai-wb-font-sans: var(--wb-font-sans,var(--font-sans,sans-serif)); --oai-wb-font-mono: var(--wb-font-mono,var(--font-mono,monospace)); --oai-wb-font-size: var(--wb-font-size,0.875rem); --oai-wb-shimmer-dark-contrast: var(--wb-shimmer-dark-contrast,var(--oai-wb-text-tertiary)); --oai-wb-shimmer-dark-secondary: var(--wb-shimmer-dark-secondary,var(--oai-wb-text-tertiary));"><div class="flex min-w-0 flex-[1_1_auto] items-center gap-[calc(var(--oai-wb-spacing)*2)]"><div class="ms-2 flex min-w-0 grow items-center text-sm font-normal select-none"><span class="min-w-0 truncate px-3 py-2 text-tertiary"><span class="text-tertiary">Writing</span></span></div></div><div class="flex flex-[0_0_auto] items-center gap-[var(--oai-wb-spacing)]"><div class="flex items-center in-data-[conversation-print]:hidden"><div class="flex items-center gap-1"><button type="button" class="no-drag cursor-interaction items-center select-none disabled:cursor-default aria-disabled:cursor-default focus:outline-hidden disabled:opacity-40 aria-disabled:opacity-40 focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-0 whitespace-nowrap flex border gap-1 rounded-full text-default aria-pressed:bg-secondary-ghost-hover border-transparent browser:not-disabled:not-aria-disabled:hover:bg-secondary-ghost-hover desktop:not-disabled:not-aria-disabled:hover:bg-secondary-ghost-hover desktop:not-disabled:not-aria-disabled:active:bg-secondary-ghost-active data-[state=open]:bg-secondary-ghost-hover [[data-control-group]_&amp;]:not-disabled:not-aria-disabled:active:bg-secondary-ghost-active h-9 gap-1.5 border-0 px-2 py-0 text-sm leading-5 aspect-square shrink-0 items-center justify-center !px-0" aria-label="Copy writing block" data-state="closed"><svg aria-hidden="true" class="X4VkKCza" focusable="false" height="20" viewBox="0 0 20 20" width="20" xmlns="http://www.w3.org/2000/svg"><use class="select-none" href="/cdn/assets/startup-v2/optimized/assets/icons-a8f1f69c9fbd79e7.svg#codex-icon-square-on-square-light-20" fill="currentColor"></use></svg></button></div></div><button type="button" class="no-drag cursor-interaction items-center select-none disabled:cursor-default aria-disabled:cursor-default focus:outline-hidden disabled:opacity-40 aria-disabled:opacity-40 focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-0 whitespace-nowrap flex border gap-1 rounded-full text-default aria-pressed:bg-secondary-ghost-hover border-transparent browser:not-disabled:not-aria-disabled:hover:bg-secondary-ghost-hover desktop:not-disabled:not-aria-disabled:hover:bg-secondary-ghost-hover desktop:not-disabled:not-aria-disabled:active:bg-secondary-ghost-active data-[state=open]:bg-secondary-ghost-hover [[data-control-group]_&amp;]:not-disabled:not-aria-disabled:active:bg-secondary-ghost-active h-9 gap-1.5 border-0 px-2 py-0 text-sm leading-5 aspect-square shrink-0 items-center justify-center !px-0" aria-label="Open editor" data-state="closed"><svg aria-hidden="true" class="X4VkKCza" focusable="false" height="20" viewBox="0 0 20 20" width="20" xmlns="http://www.w3.org/2000/svg"><use class="select-none" href="/cdn/assets/startup-v2/optimized/assets/icons-a8f1f69c9fbd79e7.svg#codex-icon-arrow-up-right-arrow-down-left-sm-light-20" fill="currentColor"></use></svg></button></div></header><div><div></div><div><div class="relative"><div class="mUPWP6aL" data-markdown-copy-content="true" dir="auto"><div class="lPlIeYV0 writing-block-editor magic-edit-minimal" data-newline-selection-appearance="default" data-table-selection-appearance="default" style="--oai-wb-spacing: var(--spacing,0.25rem); --oai-wb-text-primary: var(--wb-text-primary,var(--color-token-text-primary,var(--text-primary,#0d0d0d))); --oai-wb-text-secondary: var(--wb-text-secondary,var(--color-token-text-secondary,var(--text-secondary,#5d5d5d))); --oai-wb-text-tertiary: var(--wb-text-tertiary,var(--color-token-text-tertiary,var(--text-tertiary,#8f8f8f))); --oai-wb-surface-primary: var(--wb-surface-primary,var(--color-token-main-surface-primary,var(--main-surface-primary,#fff))); --oai-wb-surface-secondary: var(--wb-surface-secondary,var(--color-token-bg-tertiary,var(--main-surface-secondary,#f5f5f5))); --oai-wb-interactive-secondary-hover: var(--wb-interactive-secondary-hover,var(--color-token-interactive-bg-secondary-hover,var(--oai-wb-surface-secondary))); --oai-wb-border: var(--wb-border,var(--color-token-border,var(--border-light,rgb(0 0 0/8%)))); --oai-wb-border-hover: var(--wb-border-hover,var(--color-token-border-default,var(--border-medium,rgb(0 0 0/12%)))); --oai-wb-divider: var(--wb-divider,var(--color-token-border-light,var(--border-light,rgb(0 0 0/5%)))); --oai-wb-focus: var(--wb-focus,var(--color-token-focus-border,var(--border-strong,#5b9dd9))); --oai-wb-control-border: var(--wb-control-border,var(--interactive-border-focus,var(--oai-wb-focus))); --oai-wb-entity-accent: var(--wb-entity-accent,var(--theme-entity-accent,var(--oai-wb-accent))); --oai-wb-accent: var(--wb-accent,var(--interactive-label-accent-default,#0285ff)); --oai-wb-on-accent: var(--wb-on-accent,var(--bg-primary,#fff)); --oai-wb-interactive-background: var(--wb-interactive-background,var(--interactive-bg-accent-default,color-mix(in srgb,#0285ff 12%,transparent))); --oai-wb-selection: var(--wb-selection,var(--theme-user-selection-bg,var(--selection,#93c5fd))); --oai-wb-radius: var(--wb-radius,1.5rem); --oai-wb-radius-sm: var(--wb-radius-sm,0.5rem); --oai-wb-shadow: var(--wb-shadow,0 4px 80px rgb(0 0 0/2%)); --oai-wb-shadow-lg: var(--wb-shadow-lg,0 10px 30px rgb(0 0 0/12%)); --oai-wb-font-sans: var(--wb-font-sans,var(--font-sans,sans-serif)); --oai-wb-font-mono: var(--wb-font-mono,var(--font-mono,monospace)); --oai-wb-font-size: var(--wb-font-size,0.875rem); --oai-wb-shimmer-dark-contrast: var(--wb-shimmer-dark-contrast,var(--oai-wb-text-tertiary)); --oai-wb-shimmer-dark-secondary: var(--wb-shimmer-dark-secondary,var(--oai-wb-text-tertiary));"><div contenteditable="true" aria-label="Start writing" aria-multiline="true" role="textbox" translate="no" class="ProseMirror PfqProEA leading-relaxed" data-thread-reading-passage=""><h1 dir="auto"><span>🧵 WeaveOps: AI-Powered Techpack Validation &amp; Production Readiness System</span></h1><h3 dir="auto"><span>Intelligent Specification Extraction, Automated Clarification &amp; Manufacturing Workflow Management</span></h3><p dir="auto"><em><span>Turning incomplete buyer techpacks into structured, validated and production-ready specifications — one clarification at a time.</span></em></p><p dir="auto"><br><br><br><br><br class="ProseMirror-trailingBreak"></p><div contenteditable="false"><hr></div><h2 dir="auto"><span>Table of Contents</span></h2><ol start="1" data-spread="false" style="--rich-text-list-marker-width: 2ch;"><li><p dir="auto"><span>Executive Overview</span></p></li><li><p dir="auto"><span>Team &amp; Project Metadata</span></p></li><li><p dir="auto"><span>Problem Statement &amp; Proposed Solution</span></p></li><li><p dir="auto"><span>System Architecture &amp; Data Flow</span></p></li><li><p dir="auto"><span>Technical Architecture</span></p></li><li><p dir="auto"><span>Specification Intelligence &amp; Validation</span></p></li><li><p dir="auto"><span>Buyer Clarification Workflow</span></p></li><li><p dir="auto"><span>Production Readiness Assessment</span></p></li><li><p dir="auto"><span>Technology Stack</span></p></li><li><p dir="auto"><span>Repository Structure</span></p></li><li><p dir="auto"><span>Installation &amp; Execution Guide</span></p></li><li><p dir="auto"><span>Testing &amp; Engineering Verification</span></p></li><li><p dir="auto"><span>Scope &amp; Limitations</span></p></li><li><p dir="auto"><span>Future Roadmap</span></p></li></ol><div contenteditable="false"><hr></div><h2 dir="auto"><span>1. Executive Overview</span></h2><p dir="auto"><span>Textile manufacturing begins with buyer requirements, commonly shared through PDF techpacks, emails, reference images and other documents.</span></p><p dir="auto"><span>However, these documents do not always contain every detail required for production.</span></p><p dir="auto"><span>A techpack may mention a fabric colour without providing its Pantone reference, show a logo without specifying its dimensions, or describe a garment without providing complete measurements, accessories or finishing instructions.</span></p><p dir="auto"><span>These missing, ambiguous and conflicting specifications create repeated clarification cycles between buyers, merchandisers, production managers and quality-control teams.</span></p><p dir="auto"><strong><span>WeaveOps</span></strong><span> is an AI-powered specification intelligence and clarification management system designed to identify these gaps before they become production problems.</span></p><p dir="auto"><span>The system processes buyer techpacks, extracts available specifications, identifies incomplete or contradictory information, generates targeted clarification questions and tracks the resolution of every specification.</span></p><h3 dir="auto"><span>Core Objectives</span></h3><ol start="1" data-spread="false" style="--rich-text-list-marker-width: 1ch;"><li><p dir="auto"><span>Extract structured manufacturing specifications from buyer documents.</span></p></li><li><p dir="auto"><span>Identify missing, ambiguous and conflicting information.</span></p></li><li><p dir="auto"><span>Generate relevant clarification questions.</span></p></li><li><p dir="auto"><span>Track confirmation status and responsibility for unresolved fields.</span></p></li><li><p dir="auto"><span>Assess whether critical specifications are sufficiently resolved for production review.</span></p></li></ol><h3 dir="auto"><span>Core Workflow</span></h3><p dir="auto"><span>Buyer Document → AI Extraction → Specification Validation → Clarification → Confirmation Tracking → Production Readiness</span></p><div contenteditable="false"><hr></div><h2 dir="auto"><span>2. Team &amp; Project Metadata</span></h2><table><tbody><tr><th><span>Attribute</span></th><th><span>Details</span></th></tr><tr><td><span>Project Name</span></td><td><span>WeaveOps</span></td></tr><tr><td><span>Team Name</span></td><td><span>Quantum Codex</span></td></tr><tr><td><span>Institution</span></td><td><span>Kalaignar Karunanidhi Institute of Technology (KIT)</span></td></tr><tr><td><span>Domain</span></td><td><span>AI / Manufacturing / Textile Technology</span></td></tr><tr><td><span>Project Type</span></td><td><span>Applied AI – Working MVP</span></td></tr><tr><td><span>GitHub Repository</span></td><td><a href="https://github.com/Sajal-Gupta-wave/Quantum_CodeX" data-rich-text-autolink=""><span>https://github.com/Sajal-Gupta-wave/Quantum_CodeX</span></a></td></tr></tbody></table><h3 dir="auto"><span>Team Members</span></h3><table><tbody><tr><th><span>Member</span></th><th><span>Responsibility</span></th></tr><tr><td><span>Sajal Gupta</span></td><td><span>Team Lead &amp; System Integration</span></td></tr><tr><td><span>Prasanna D G</span></td><td><span>PDF Processing</span></td></tr><tr><td><span>Abhinav Hari K</span></td><td><span>AI Specification Extraction</span></td></tr><tr><td><span>Arya Manoj</span></td><td><span>Validation &amp; Intelligence</span></td></tr><tr><td><span>Poojana E V</span></td><td><span>Frontend &amp; Workflow Management</span></td></tr></tbody></table><div contenteditable="false"><hr></div><h2 dir="auto"><span>3. Problem Statement &amp; Proposed Solution</span></h2><h3 dir="auto"><span>The Problem</span></h3><p dir="auto"><span>A typical textile techpack may contain:</span></p><ul data-spread="false"><li><p dir="auto"><span>Garment sketches and reference images.</span></p></li><li><p dir="auto"><span>Fabric composition and yarn specifications.</span></p></li><li><p dir="auto"><span>Fabric colour and colour references.</span></p></li><li><p dir="auto"><span>Logo placement, dimensions and application method.</span></p></li><li><p dir="auto"><span>Measurements and size charts.</span></p></li><li><p dir="auto"><span>Buttons, labels, patches and accessories.</span></p></li><li><p dir="auto"><span>Washing and finishing instructions.</span></p></li><li><p dir="auto"><span>Folding, tagging and packaging requirements.</span></p></li></ul><p dir="auto"><span>Not all these details are consistently provided.</span></p><p dir="auto"><span>The result is a manual clarification process that can delay sampling, increase communication overhead and create avoidable manufacturing errors.</span></p><h3 dir="auto"><span>Our Solution</span></h3><p dir="auto"><span>WeaveOps introduces an intelligent validation layer between buyer documentation and manufacturing execution.</span></p><p dir="auto"><span>Instead of simply extracting text, it evaluates whether the extracted specifications are sufficiently complete and consistent.</span></p><table><tbody><tr><th><span>Conventional Workflow</span></th><th><span>WeaveOps Workflow</span></th></tr><tr><td><span>Manual document inspection</span></td><td><span>AI-assisted extraction</span></td></tr><tr><td><span>Manual gap identification</span></td><td><span>Automated validation</span></td></tr><tr><td><span>Repeated clarification messages</span></td><td><span>Structured clarification questions</span></td></tr><tr><td><span>Scattered confirmation records</span></td><td><span>Centralized status tracking</span></td></tr><tr><td><span>Manual readiness assessment</span></td><td><span>Specification-based readiness indicators</span></td></tr></tbody></table><div contenteditable="false"><hr></div><h2 dir="auto"><span>4. System Architecture &amp; Data Flow</span></h2><h3 dir="auto"><span>4.1 End-to-End Pipeline</span></h3><pre><code class="language-mermaid"><span>flowchart TD
  flowchart TD
    A["Buyer Techpack PDF"] --> B["PDF Upload - Streamlit"]
    B --> C["Text Extraction - PyMuPDF"]
    C --> D["Page-wise Extracted Text"]
    D --> E["Gemini AI Specification Extraction"]
    E --> F["Structured Specification Data"]
    F --> G["Validation Engine"]

    G --> H["Missing Specifications"]
    G --> I["Ambiguous Specifications"]
    G --> J["Conflicting Specifications"]

    H --> K["Clarification Questions"]
    I --> K
    J --> K

    K --> L["Buyer / Merchandiser Response"]
    L --> M["Confirmation Tracking"]
    M --> N["Production Readiness Assessment"]
    N --> O["Dashboard and Order Status"]
    O --> P[("SQLite Database")]</span></code></pre><h3 dir="auto"><span>4.2 Core Processing Components</span></h3><table><tbody><tr><th><span>Component</span></th><th><span>Responsibility</span></th></tr><tr><td><span>Document Upload</span></td><td><span>Accept buyer techpack PDFs</span></td></tr><tr><td><span>PDF Processor</span></td><td><span>Extract text while preserving page references</span></td></tr><tr><td><span>AI Extractor</span></td><td><span>Identify manufacturing specifications</span></td></tr><tr><td><span>Validator</span></td><td><span>Detect missing, ambiguous and conflicting fields</span></td></tr><tr><td><span>Clarification Engine</span></td><td><span>Generate questions for unresolved specifications</span></td></tr><tr><td><span>Readiness Engine</span></td><td><span>Evaluate critical specification completion</span></td></tr><tr><td><span>Database</span></td><td><span>Persist order and specification information</span></td></tr><tr><td><span>Dashboard</span></td><td><span>Display analysis and order status</span></td></tr></tbody></table><h3 dir="auto"><span>4.3 Information Flow</span></h3><p dir="auto"><span>The original buyer document is the source of truth.</span></p><p dir="auto"><span>Extracted information retains its source page and supporting text wherever available. AI-generated interpretations are treated as candidates for validation, not automatically accepted manufacturing instructions.</span></p><div contenteditable="false"><hr></div><h2 dir="auto"><span>5. Technical Architecture</span></h2><h3 dir="auto"><span>5.1 PDF Processing</span></h3><p dir="auto"><span>WeaveOps uses PyMuPDF to extract text from uploaded PDF documents.</span></p><p dir="auto"><span>The extraction module preserves page numbers so that specifications can be traced back to their original document location.</span></p><p dir="auto"><span>Example output:</span></p><pre><code class="language-python"><span>[
    {
        "page": 1,
        "text": "Product: Men's Polo T-Shirt..."
    },
    {
        "page": 2,
        "text": "Fabric: 100% Cotton..."
    }
]</span></code></pre><p dir="auto"><strong><span>Implementation:</span></strong><span> </span><code dir="ltr"><span>modules/pdf_processor.py</span></code></p><h3 dir="auto"><span>5.2 AI Specification Extraction</span></h3><p dir="auto"><span>Google Gemini is used to interpret extracted document text and identify relevant manufacturing specifications.</span></p><p dir="auto"><span>The intended structured output includes:</span></p><pre><code class="language-json"><span>{
  "fabric_composition": "100% Cotton",
  "fabric_colour": "Navy Blue",
  "colour_code": null,
  "logo_method": "Embroidery",
  "logo_size": null,
  "logo_placement": "Left Chest",
  "yarn_count": null,
  "washing_instructions": null
}</span></code></pre><p dir="auto"><span>Unavailable details should remain null rather than being invented by the AI.</span></p><p dir="auto"><strong><span>Implementation:</span></strong><span> </span><code dir="ltr"><span>modules/ai_extractor.py</span></code></p><h3 dir="auto"><span>5.3 Structured Data Validation</span></h3><p dir="auto"><span>The validation layer evaluates extracted specifications using deterministic rules.</span></p><p dir="auto"><span>It distinguishes between:</span></p><ul data-spread="false"><li><p dir="auto"><span>Missing: A required detail is absent.</span></p></li><li><p dir="auto"><span>Ambiguous: A detail exists but is insufficiently specific.</span></p></li><li><p dir="auto"><span>Conflict: Two or more specifications contradict each other.</span></p></li><li><p dir="auto"><span>Confirmed: A specification has been explicitly verified.</span></p></li><li><p dir="auto"><span>Yet to be Confirmed: A clarification is still pending.</span></p></li><li><p dir="auto"><span>Not Applicable: The field has been explicitly marked irrelevant.</span></p></li></ul><p dir="auto"><strong><span>Implementation:</span></strong><span> </span><code dir="ltr"><span>modules/validator.py</span></code></p><div contenteditable="false"><hr></div><h2 dir="auto"><span>6. Specification Intelligence &amp; Validation</span></h2><h3 dir="auto"><span>6.1 Example Validation Record</span></h3><pre><code class="language-json"><span>{
  "field_name": "fabric_colour",
  "value": "Navy Blue",
  "status": "ambiguous",
  "source_page": 2,
  "evidence": "Dark navy shade",
  "issue": "Exact colour reference not provided",
  "clarification_question": "Please provide the Pantone colour code."
}</span></code></pre><h3 dir="auto"><span>6.2 Example Validation Scenarios</span></h3><table><tbody><tr><th><span>Specification</span></th><th><span>Extracted Information</span></th><th><span>Issue</span></th><th><span>Clarification</span></th></tr><tr><td><span>Fabric Colour</span></td><td><span>Navy Blue</span></td><td><span>Ambiguous</span></td><td><span>Provide Pantone code</span></td></tr><tr><td><span>Logo Size</span></td><td><span>Not mentioned</span></td><td><span>Missing</span></td><td><span>Confirm logo dimensions</span></td></tr><tr><td><span>Fabric Composition</span></td><td><span>100% Cotton / 60% Cotton, 40% Polyester</span></td><td><span>Conflict</span></td><td><span>Confirm final composition</span></td></tr><tr><td><span>Logo Method</span></td><td><span>Embroidery</span></td><td><span>Present</span></td><td><span>Verify dimensions and placement</span></td></tr><tr><td><span>Washing</span></td><td><span>Not specified</span></td><td><span>Missing</span></td><td><span>Confirm wash instructions</span></td></tr></tbody></table><p dir="auto"><span>These are illustrative examples of expected system behaviour, not claims that every scenario has already been implemented.</span></p><h3 dir="auto"><span>6.3 Validation Workflow</span></h3><pre><code class="language-mermaid"><span>flowchart TD
   flowchart TD
    A["Extracted Specification"] --> B{"Specification Present?"}
    
    B -- No --> C["MISSING"]
    B -- Yes --> D{"Clear and Complete?"}
    
    D -- No --> E["AMBIGUOUS"]
    D -- Yes --> F{"Contradicts Another Field?"}
    
    F -- Yes --> G["CONFLICT"]
    F -- No --> H["READY FOR CONFIRMATION"]
    
    C --> I["Generate Clarification Question"]
    E --> I
    G --> I
    
    I --> J["Buyer Response"]
    J --> K{"Response Valid?"}
    
    K -- Yes --> L["CONFIRMED"]
    K -- Not Applicable --> M["NOT APPLICABLE"]
    K -- "No / Incomplete" --> N["YET TO BE CONFIRMED"]
</span></code></pre><div contenteditable="false"><hr></div><h2 dir="auto"><span>7. Buyer Clarification Workflow</span></h2><p dir="auto"><span>Identifying an issue is only the first step.</span></p><p dir="auto"><span>WeaveOps is designed to organize the clarification process between the relevant stakeholders.</span></p><h3 dir="auto"><span>Intended Clarification Lifecycle</span></h3><ol start="1" data-spread="false" style="--rich-text-list-marker-width: 1ch;"><li><p dir="auto"><span>Identify an unresolved specification.</span></p></li><li><p dir="auto"><span>Generate a targeted clarification question.</span></p></li><li><p dir="auto"><span>Assign the question to the appropriate stakeholder.</span></p></li><li><p dir="auto"><span>Record the response.</span></p></li><li><p dir="auto"><span>Update the specification status.</span></p></li><li><p dir="auto"><span>Recalculate production readiness.</span></p></li></ol><h3 dir="auto"><span>Confirmation Statuses</span></h3><table><tbody><tr><th><span>Status</span></th><th><span>Meaning</span></th></tr><tr><td><span>Confirmed</span></td><td><span>Detail has been verified</span></td></tr><tr><td><span>Yet to be Confirmed</span></td><td><span>Awaiting clarification</span></td></tr><tr><td><span>Not Applicable</span></td><td><span>Explicitly marked as irrelevant</span></td></tr><tr><td><span>Missing</span></td><td><span>Required information is absent</span></td></tr><tr><td><span>Ambiguous</span></td><td><span>Information needs clarification</span></td></tr><tr><td><span>Conflict</span></td><td><span>Contradictory information requires resolution</span></td></tr></tbody></table><p dir="auto"><span>The system is designed to retain the question, response, owner and deadline associated with unresolved specifications.</span></p><div contenteditable="false"><hr></div><h2 dir="auto"><span>8. Production Readiness Assessment</span></h2><p dir="auto"><span>WeaveOps uses unresolved specification information to provide a production-readiness overview.</span></p><p dir="auto"><span>A specification marked as missing, ambiguous or conflicting should not silently be treated as confirmed.</span></p><h3 dir="auto"><span>Proposed Readiness Logic</span></h3><pre><code class="language-mermaid"><span>flowchart TD
flowchart TD
    A["Set Deadline"] --> B["Await Buyer Response"]
    B --> C["Update Specification Status"]
    
    D["Order Created"] --> E["Review Specification Status"]
    C --> E
    
    E --> F{"Any Unresolved Critical Fields?"}
    
    F -- Yes --> G["Generate Buyer Questions"]
    G --> H["Assign Responsible Person"]
    H --> A
    
    F -- No --> I["Critical Specifications Confirmed"]
    I --> J["Production Readiness Assessment"]
    J --> K["Ready for Production Review"]
</span></code></pre><p dir="auto"><span>The readiness assessment is a decision-support indicator. It does not replace buyer approval, technical review, quality-control checks or factory authorization.</span></p><div contenteditable="false"><hr></div><h2 dir="auto"><span>9. Technology Stack</span></h2><table><tbody><tr><th><span>Technology</span></th><th><span>Purpose</span></th></tr><tr><td><span>Python</span></td><td><span>Core application logic</span></td></tr><tr><td><span>Streamlit</span></td><td><span>Interactive frontend</span></td></tr><tr><td><span>Google Gemini API</span></td><td><span>AI-assisted specification extraction</span></td></tr><tr><td><span>PyMuPDF</span></td><td><span>PDF text extraction</span></td></tr><tr><td><span>Pydantic</span></td><td><span>Structured data validation</span></td></tr><tr><td><span>SQLite</span></td><td><span>Local data persistence</span></td></tr><tr><td><span>python-dotenv</span></td><td><span>Environment variable management</span></td></tr><tr><td><span>Git &amp; GitHub</span></td><td><span>Version control and collaboration</span></td></tr></tbody></table><div contenteditable="false"><hr></div><h2 dir="auto"><span>10. Repository Structure</span></h2><pre><code class="language-text"><span>Quantum_CodeX/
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
└── test_pdf.py</span></code></pre><h3 dir="auto"><span>Module Responsibilities</span></h3><table><tbody><tr><th><span>File</span></th><th><span>Description</span></th></tr><tr><td><code dir="ltr"><span>app.py</span></code></td><td><span>Main Streamlit application</span></td></tr><tr><td><code dir="ltr"><span>database/db.py</span></code></td><td><span>Database connection and persistence</span></td></tr><tr><td><code dir="ltr"><span>models/schema.py</span></code></td><td><span>Structured specification models</span></td></tr><tr><td><code dir="ltr"><span>modules/ai_extractor.py</span></code></td><td><span>Gemini-based extraction</span></td></tr><tr><td><code dir="ltr"><span>modules/pdf_processor.py</span></code></td><td><span>PDF text extraction</span></td></tr><tr><td><code dir="ltr"><span>modules/readiness.py</span></code></td><td><span>Production-readiness evaluation</span></td></tr><tr><td><code dir="ltr"><span>modules/validator.py</span></code></td><td><span>Specification validation</span></td></tr><tr><td><code dir="ltr"><span>tests/</span></code></td><td><span>Automated validation tests</span></td></tr></tbody></table><div contenteditable="false"><hr></div><h2 dir="auto"><span>11. Installation &amp; Execution Guide</span></h2><h3 dir="auto"><span>11.1 Prerequisites</span></h3><ul data-spread="false"><li><p dir="auto"><span>Python 3.x</span></p></li><li><p dir="auto"><span>Git</span></p></li><li><p dir="auto"><span>Google Gemini API key</span></p></li></ul><h3 dir="auto"><span>11.2 Clone the Repository</span></h3><pre><code class="language-bash"><span>git clone https://github.com/Sajal-Gupta-wave/Quantum_CodeX.git
cd Quantum_CodeX</span></code></pre><h3 dir="auto"><span>11.3 Create a Virtual Environment</span></h3><pre><code class="language-bash"><span>python -m venv venv</span></code></pre><p dir="auto"><span>Activate it on Windows:</span></p><pre><code class="language-cmd"><span>venv\Scripts\activate</span></code></pre><h3 dir="auto"><span>11.4 Install Dependencies</span></h3><pre><code class="language-bash"><span>pip install -r requirements.txt</span></code></pre><h3 dir="auto"><span>11.5 Configure Environment Variables</span></h3><p dir="auto"><span>Create a </span><code dir="ltr"><span>.env</span></code><span> file in the project root:</span></p><pre><code class="language-env"><span>GEMINI_API_KEY=your_api_key_here</span></code></pre><p dir="auto"><span>Never commit </span><code dir="ltr"><span>.env</span></code><span> or expose API keys in the repository.</span></p><h3 dir="auto"><span>11.6 Run the Application</span></h3><pre><code class="language-bash"><span>streamlit run app.py</span></code></pre><div contenteditable="false"><hr></div><h2 dir="auto"><span>12. Testing &amp; Engineering Verification</span></h2><p dir="auto"><span>Testing is focused on verifying each module independently before integrating the complete workflow.</span></p><h3 dir="auto"><span>Current Verification</span></h3><ul data-spread="false"><li><p dir="auto"><span>Python virtual environment configured.</span></p></li><li><p dir="auto"><span>Required packages installed and import-tested.</span></p></li><li><p dir="auto"><span>PDF extraction module implemented.</span></p></li><li><p dir="auto"><span>PDF extraction tested using an in-memory sample document.</span></p></li><li><p dir="auto"><span>Extracted text and page references verified.</span></p></li></ul><h3 dir="auto"><span>Planned Integration Tests</span></h3><table><tbody><tr><th><span>Test</span></th><th><span>Expected Result</span></th></tr><tr><td><span>Upload valid PDF</span></td><td><span>Document accepted</span></td></tr><tr><td><span>Extract PDF text</span></td><td><span>Page-wise text returned</span></td></tr><tr><td><span>Extract missing fields</span></td><td><span>Unavailable fields identified</span></td></tr><tr><td><span>Detect ambiguity</span></td><td><span>Clarification required</span></td></tr><tr><td><span>Detect conflict</span></td><td><span>Conflicting values flagged</span></td></tr><tr><td><span>Submit buyer response</span></td><td><span>Field status updated</span></td></tr><tr><td><span>Evaluate readiness</span></td><td><span>Unresolved critical fields identified</span></td></tr><tr><td><span>Reload order</span></td><td><span>Persisted information retrieved</span></td></tr></tbody></table><p dir="auto"><span>Only tests actually executed should be marked as passed in future updates.</span></p><div contenteditable="false"><hr></div><h2 dir="auto"><span>13. Scope &amp; Limitations</span></h2><h3 dir="auto"><span>Current MVP Scope</span></h3><p dir="auto"><span>WeaveOps is being developed as a working prototype focused on the document-to-validation-to-clarification workflow.</span></p><p dir="auto"><span>The initial implementation is designed for PDF-based techpacks and structured specification analysis.</span></p><h3 dir="auto"><span>Current Limitations</span></h3><ul data-spread="false"><li><p dir="auto"><span>Scanned PDFs may require OCR support.</span></p></li><li><p dir="auto"><span>Complex garment sketches and embedded reference images require additional visual processing.</span></p></li><li><p dir="auto"><span>AI extraction may require human verification.</span></p></li><li><p dir="auto"><span>The initial prototype uses a local database.</span></p></li><li><p dir="auto"><span>Production readiness is an advisory assessment, not manufacturing authorization.</span></p></li><li><p dir="auto"><span>No formal guarantee of error-free extraction is claimed.</span></p></li></ul><div contenteditable="false"><hr></div><h2 dir="auto"><span>14. Future Roadmap</span></h2><table><tbody><tr><th><span>Enhancement</span></th><th><span>Purpose</span></th></tr><tr><td><span>Image and sketch understanding</span></td><td><span>Extract information from visual techpack references</span></td></tr><tr><td><span>AI voice clarification</span></td><td><span>Allow stakeholders to respond through voice</span></td></tr><tr><td><span>Automated reminders</span></td><td><span>Follow up on pending confirmations</span></td></tr><tr><td><span>Escalation workflow</span></td><td><span>Notify responsible stakeholders about overdue issues</span></td></tr><tr><td><span>Advanced analytics</span></td><td><span>Track recurring specification gaps</span></td></tr><tr><td><span>Multi-order dashboard</span></td><td><span>Manage several buyer orders</span></td></tr><tr><td><span>Cloud database</span></td><td><span>Enable shared access across manufacturing teams</span></td></tr><tr><td><span>ERP integration</span></td><td><span>Connect with existing production systems</span></td></tr></tbody></table><div contenteditable="false"><hr></div><h2 dir="auto"><span>Project Vision</span></h2><p dir="auto"><strong><span>WeaveOps aims to make manufacturing specifications clearer before manufacturing begins.</span></strong></p><p dir="auto"><span>By combining document intelligence, structured validation and organized stakeholder communication, the system aims to reduce avoidable clarification cycles and improve visibility across the textile production workflow.</span></p><div contenteditable="false"><hr></div><p dir="auto"><em><span>Built by Team Quantum Codex | KIT – Coimbatore</span></em></p></div></div></div></div></div></div></div><div aria-hidden="true" class="pointer-events-none absolute inset-0 rounded-[inherit] z-[2] [box-shadow:inset_0_0_0_1px_var(--oai-wb-border)] group-hover/writing-block-surface:[box-shadow:inset_0_0_0_1px_var(--oai-wb-border-hover)]"></div></div>
