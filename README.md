# Playwright + BDD + SQL Test Automation Framework

A Python test framework that combines three skills in one project:

- **UI automation with Playwright** (Python), using the Page Object Model
- **BDD with Gherkin feature files** (pytest-bdd), the same Given/When/Then style as Cucumber
- **SQL data validation** with SQLite, the queries a QA runs to check data after a UI or API action

It also ships with a **Jenkinsfile** (parameterised pipeline) and a **GitHub Actions** workflow.

UI tests run against the public practice site [the-internet.herokuapp.com](https://the-internet.herokuapp.com). The SQL tests use their own in-memory SQLite database. No client or employer data is used.

## What is covered (26 tests)

| Area | Tests |
|------|-------|
| Login feature | valid login, 3 invalid-credential combinations (scenario outline), logout |
| Dropdown feature | choose each option (scenario outline) |
| Dynamic elements | add several elements and remove one, empty start state |
| Checkboxes | default state, toggle both |
| SQL integrity | duplicate emails, orphan orders, orders without items, order total = sum of items, positive quantities |
| SQL reporting | orders per status, revenue excluding cancelled, customers with no orders, top customer, best-selling product, monthly counts, above-average orders, customers per city |
| SQL negative | a duplicate email check that detects planted bad data, a CHECK constraint rejecting an invalid status |

## Project structure

```
features/           Gherkin feature files (what the system should do)
tests/step_defs/    Step definitions that connect Gherkin steps to Playwright code
tests/              conftest.py (db fixture, screenshot on failure) and SQL tests
pages/              Page objects (Login, Dropdown, Dynamic Elements, Checkboxes)
db/                 schema.sql and seed.sql for the SQL tests
utils/              Config (base URL, demo credentials)
Jenkinsfile         Declarative pipeline with a SUITE parameter
.github/            GitHub Actions workflow
```

## Setup

```bash
git clone https://github.com/Archana2385293/playwright-bdd-sql-framework.git
cd playwright-bdd-sql-framework
python -m venv venv
venv\Scripts\activate        # Windows (on Mac/Linux: source venv/bin/activate)
pip install -r requirements.txt
playwright install chromium
```

## Running the tests

```bash
pytest                       # everything
pytest -m smoke              # quick UI checks
pytest -m ui                 # all Gherkin UI scenarios
pytest -m sql                # database tests only
pytest --headed              # watch the browser
pytest --browser firefox     # another browser
pytest -k "login"            # by name
```

Playwright's pytest plugin provides the `page` fixture, so no driver setup is needed and waits are automatic.

## Why these choices

- **Gherkin + step definitions** keep scenarios readable for non-technical people, and steps are reused across scenarios.
- **Scenario Outline with Examples** covers many data combinations from one scenario.
- **Playwright auto-waiting** removes most explicit waits and reduces flaky tests.
- **SQL checks in code** make data validation repeatable instead of a manual query in a database tool.
- **Fresh database per test**: the `db` fixture rebuilds SQLite from `schema.sql` and `seed.sql`, so tests never depend on each other.

## CI/CD

- `Jenkinsfile`: choose `smoke`, `ui`, `sql` or `all`, set the target URL, and the report and screenshots are archived.
- `.github/workflows/tests.yml`: runs everything on every push and uploads the report.

## Author

Archana Goud, QA Automation Engineer, Hyderabad.
[LinkedIn](https://www.linkedin.com/in/archana-goud-7697111ab/)
