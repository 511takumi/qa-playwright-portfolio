[![Playwright QA Tests](https://github.com/511takumi/qa-playwright-portfolio/actions/workflows/tests.yml/badge.svg)](https://github.com/511takumi/qa-playwright-portfolio/actions/workflows/tests.yml)
# QA Automation Portfolio (Python + Playwright + Pytest)

Automated UI and API test framework built with Python, Playwright, and Pytest.

## Tech Stack
- **Language:** Python 3
- **Test Runner:** Pytest
- **UI & API Automation:** Playwright
- **Design Pattern:** Page Object Model (POM)

## Project Structure
- `pages/` — Page Object classes and UI locators
- `test/test_shop.py` — End-to-end UI tests (login validation, checkout flow)
- `test/test_api_shop.py` — REST API CRUD tests (`GET`, `POST`, `PUT`, `DELETE`)
- `conftest.py` — Pytest fixtures (`browser`, `page`, `api_request_context`)

## How to Run
```bash
pip install pytest playwright
playwright install
python -m pytest -W ignore -v
```
