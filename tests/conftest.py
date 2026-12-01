import os
import sqlite3
from pathlib import Path

import pytest

DB_DIR = Path(__file__).resolve().parent.parent / "db"


@pytest.fixture
def db():
    """In-memory SQLite database built fresh from schema.sql and seed.sql for every test."""
    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row
    conn.executescript((DB_DIR / "schema.sql").read_text())
    conn.executescript((DB_DIR / "seed.sql").read_text())
    yield conn
    conn.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Save a screenshot when a browser test fails."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        if page:
            os.makedirs("screenshots", exist_ok=True)
            page.screenshot(path=f"screenshots/{item.name}.png")
