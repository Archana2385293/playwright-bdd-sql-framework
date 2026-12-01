"""Database validation practice: the queries a QA runs to check data after a UI or API action.

Uses an in-memory SQLite database built from db/schema.sql and db/seed.sql.
"""
import pytest

pytestmark = pytest.mark.sql


def rows(db, query, params=()):
    return [tuple(r) for r in db.execute(query, params).fetchall()]


# ---------- data integrity ----------

def test_no_duplicate_customer_emails(db):
    duplicates = rows(db, """
        SELECT email, COUNT(*) FROM customers
        GROUP BY email HAVING COUNT(*) > 1
    """)
    assert duplicates == []


def test_no_orders_without_a_customer(db):
    orphans = rows(db, """
        SELECT o.order_id FROM orders o
        LEFT JOIN customers c ON c.customer_id = o.customer_id
        WHERE c.customer_id IS NULL
    """)
    assert orphans == []


def test_every_order_has_at_least_one_item(db):
    empty = rows(db, """
        SELECT o.order_id FROM orders o
        LEFT JOIN order_items i ON i.order_id = o.order_id
        WHERE i.item_id IS NULL
    """)
    assert empty == []


def test_order_total_equals_sum_of_its_items(db):
    mismatched = rows(db, """
        SELECT o.order_id, o.total, ROUND(SUM(i.quantity * i.unit_price), 2) AS items_total
        FROM orders o JOIN order_items i ON i.order_id = o.order_id
        GROUP BY o.order_id, o.total
        HAVING ROUND(o.total, 2) <> ROUND(SUM(i.quantity * i.unit_price), 2)
    """)
    assert mismatched == []


def test_item_quantities_are_positive(db):
    bad = rows(db, "SELECT item_id FROM order_items WHERE quantity <= 0")
    assert bad == []


# ---------- reporting queries ----------

def test_orders_per_status(db):
    result = dict(rows(db, "SELECT status, COUNT(*) FROM orders GROUP BY status"))
    assert result == {"DELIVERED": 3, "SHIPPED": 1, "CANCELLED": 1, "PLACED": 1}


def test_revenue_excludes_cancelled_orders(db):
    (revenue,) = rows(db, "SELECT ROUND(SUM(total), 2) FROM orders WHERE status <> 'CANCELLED'")[0]
    assert revenue == pytest.approx(201.89)


def test_customers_with_no_orders(db):
    names = rows(db, """
        SELECT c.name FROM customers c
        LEFT JOIN orders o ON o.customer_id = c.customer_id
        WHERE o.order_id IS NULL
    """)
    assert names == [("Sneha Patil",)]


def test_top_customer_by_spend(db):
    top = rows(db, """
        SELECT c.name, ROUND(SUM(o.total), 2) AS spend
        FROM customers c JOIN orders o ON o.customer_id = c.customer_id
        WHERE o.status <> 'CANCELLED'
        GROUP BY c.customer_id ORDER BY spend DESC LIMIT 1
    """)
    assert top == [("Kiran Kumar", 59.98)]


def test_best_selling_product_by_quantity(db):
    top = rows(db, """
        SELECT p.name, SUM(i.quantity) AS units
        FROM order_items i JOIN products p ON p.product_id = i.product_id
        GROUP BY p.product_id ORDER BY units DESC, p.name LIMIT 1
    """)
    assert top == [("Backpack", 4)]


def test_monthly_order_count(db):
    result = rows(db, """
        SELECT substr(order_date, 1, 7) AS month, COUNT(*)
        FROM orders GROUP BY month ORDER BY month
    """)
    assert result == [("2026-01", 1), ("2026-02", 2), ("2026-03", 3)]


def test_orders_above_average_total(db):
    ids = [r[0] for r in rows(db, """
        SELECT order_id FROM orders
        WHERE total > (SELECT AVG(total) FROM orders)
        ORDER BY order_id
    """)]
    assert ids == [101, 103, 105]


def test_customers_per_city(db):
    result = rows(db, "SELECT city, COUNT(*) FROM customers GROUP BY city ORDER BY city")
    assert result == [("Bengaluru", 1), ("Hyderabad", 2), ("Pune", 2)]


# ---------- proving the checks can fail ----------

def test_duplicate_email_check_detects_bad_data(db):
    db.execute("INSERT INTO customers VALUES (6, 'Copy Cat', 'ananya@example.com', 'Pune')")
    duplicates = rows(db, """
        SELECT email FROM customers GROUP BY email HAVING COUNT(*) > 1
    """)
    assert duplicates == [("ananya@example.com",)]


def test_status_constraint_rejects_invalid_value(db):
    import sqlite3
    with pytest.raises(sqlite3.IntegrityError):
        db.execute("INSERT INTO orders VALUES (999, 1, '2026-04-01', 'UNKNOWN', 10.0)")
