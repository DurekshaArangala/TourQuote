
# 🌴 TourQuote

AI-powered Multi-Agency Tour Quote & Q&A Assistant.

## 1. Project Overview

Tourquote helps Sri Lankan tour operators manage tourist
inquiries, generate quotations and answer questions about
agency-specific policies.

The system supports two independent tour agencies:

- Ceylon Heritage Rides
- Southern Coast Tours

## 2. Main Features

- Multi-agency selection.
- Agency-specific vehicle and policy inspection.
- AI-powered tourist message extraction.
- Automatic vehicle selection based on passenger capacity.
- Deterministic quotation calculation using Python.
- WhatsApp-ready quotation generation.
- Agency-specific tourist Q&A.
- Missing information and capacity validation.
- API endpoints with Pydantic validation.

## 3. Technology Stack

- Python
- FastAPI
- SQLite
- SQLAlchemy
- Pydantic
- Groq LLM API
- Streamlit
- Pytest

## 4. Project Architecture

The project follows a modular architecture.

- API: Handles HTTP requests.
- Core: Application configuration and prompts.
- Database: Stores agencies, vehicles and policies.
- Schemas: Validates API requests and responses.
- Services: Handles AI integration and business logic.
- Frontend: Streamlit user interface.
- Tests: Automated application tests.

## 5. Requirements

- Python 3.12
- Git
- Groq API key

## 6. Installation

Clone the repository:

```bash
git clone REPOSITORY_URL
cd RepoName
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file using `.env.example`.

Configure:

- GROQ_API_KEY
- LLM_MODEL
- DATABASE_URL

## 7. Database Initialization

Run:

```bash
python -m app.db.seed
```

This creates the SQLite tables and inserts the sample agency data.

## 8. Run the Backend

```bash
uvicorn app.main:app --reload
```

Backend:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

## 9. Run the Frontend

Open a second terminal:

```bash
streamlit run frontend/streamlit_app.py
```

Frontend:

http://localhost:8501

## 10. Run Tests

```bash
pytest -v
```

## 11. Architecture Decisions

The application uses FastAPI for a modular backend
and SQLite for lightweight relational data storage.

An LLM extracts unstructured tourist messages and generates
natural-language responses. Python handles vehicle selection,
passenger capacity validation and all quotation calculations.

Agency-specific database filtering ensures that vehicle
and policy information is retrieved only for the selected
agency.

Streamlit provides a simple interactive interface for
agency inspection, quotation generation and tourist Q&A.

## 12. Cost Considerations

The prototype uses local SQLite storage and a free-tier
LLM API where available. It does not require paid cloud
hosting or a paid database service.

## 13. Disclaimer

This is a prototype for the ISTA LABS technical assessment.
Generated quotations are estimates and do not confirm bookings.

