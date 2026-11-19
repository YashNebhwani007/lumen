# Contributing to Lumen

Thank you for your interest in contributing to Lumen! This document details how to set up your local development environment, run the test suite, and submit pull requests.

---

## 1. Local Environment Setup

### Prerequisites
- Python 3.11+
- Node.js 18+ and npm
- Free Groq API Key (`gsk_...`)

### Backend Setup
```bash
# Clone the repository
git clone https://github.com/YashNebhwani007/lumen.git
cd lumen

# Create and activate Python virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies in editable mode
pip install -e ".[dev]"

# Configure environment variables
cp .env.example .env
```

### Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

---

## 2. Code Quality & Standards

We enforce strict Python formatting and linting:

- **Linter & Formatter:** [Ruff](https://docs.astral.sh/ruff/)
- **Target Version:** Python 3.11
- **Max Line Length:** 100 characters

Run checks before pushing:
```bash
ruff check backend/
ruff format --check backend/
```

---

## 3. Testing Guidelines

- **Framework:** `pytest` with `pytest-asyncio`
- Run test suite:
  ```bash
  pytest backend/tests/ -v
  ```
- Always mock third-party network API calls (Groq) during unit tests.

---

## 4. Conventional Commits

We follow standard Conventional Commits:
- `feat:` New features, API endpoints, or UI capabilities
- `fix:` Bug fixes or repair logic
- `test:` Unit or integration test suites
- `docs:` Documentation and ADR additions
- `refactor:` Code refactoring without behavior modification
- `chore:` Build scripts, dependencies, or maintenance
