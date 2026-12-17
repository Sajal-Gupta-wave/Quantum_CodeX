# 

# \# WeaveOps

# \### AI-Powered Techpack Validation \& Production Readiness System

# 

# WeaveOps is an AI-assisted system designed to help textile manufacturers identify missing, ambiguous, and conflicting specifications in buyer techpacks before production begins.

# 

# \## Problem

# Buyer techpacks may contain incomplete or unclear information about fabric, colour, logos, measurements, accessories, washing, and packing. Manual clarification can delay sampling and production.

# 

# \## Proposed Solution

# WeaveOps aims to:

# 1\. Accept buyer techpack PDF documents.

# 2\. Extract specifications using document processing and AI.

# 3\. Identify missing, ambiguous, and conflicting information.

# 4\. Generate targeted clarification questions.

# 5\. Track specification confirmation status.

# 6\. Display production readiness based on unresolved details.

# 

# \## Technology Stack

# \- Python

# \- Streamlit

# \- PyMuPDF

# \- Google Gemini API

# \- Pydantic

# \- SQLite

# 

# \## Current Development Status

# 

# \*\*Completed\*\*

# \- Initial project structure and GitHub repository setup.

# \- Python virtual environment and dependency installation.

# \- PDF text extraction module with page-number preservation.

# \- Basic PDF extraction test successfully executed.

# 

# \*\*In Progress\*\*

# \- Gemini-powered specification extraction.

# \- Missing, ambiguous, and conflict detection.

# \- Clarification workflow and readiness calculation.

# \- Streamlit interface and SQLite integration.

# 

# \## Run Locally

# 

# ```bash

# python -m venv venv

# venv\\Scripts\\activate

# pip install -r requirements.txt

# ```

# 

# Create a `.env` file and add your Gemini API key:

# 

# ```text

# GEMINI\_API\_KEY=your\_api\_key\_here

# ```

# 

# The application is currently under active development. Features listed as in progress are not yet implemented.

# 

# \## Team

# \*\*Quantum Codex\*\*

# 

