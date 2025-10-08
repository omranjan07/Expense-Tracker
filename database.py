import sqlite3

def connect_db():
    conn = sqlite3.connect("expenses.db")
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                amount REAL NOT NULL,
                date TEXT NOT NULL,
                note TEXT,
                category TEXT
                )''')
    conn.commit()
    return conn

def add_expense(amount, date, note, category):
    conn = connect_db()
    c = conn.cursor()
    c.execute("INSERT INTO expenses (amount, date, note, category) VALUES (?, ?, ?, ?)",
              (amount, date, note, category))
    conn.commit()
    conn.close()

def view_expenses():
    conn = connect_db()
    c = conn.cursor()
    c.execute("SELECT * FROM expenses ORDER BY date DESC")
    rows = c.fetchall()
    conn.close()
    return rows

def update_expense(expense_id, amount, date, note, category):
    conn = connect_db()
    c = conn.cursor()
    c.execute("UPDATE expenses SET amount=?, date=?, note=?, category=? WHERE id=?",
              (amount, date, note, category, expense_id))
    conn.commit()
    conn.close()

def delete_expense(expense_id):
    conn = connect_db()
    c = conn.cursor()
    c.execute("DELETE FROM expenses WHERE id=?", (expense_id,))
    conn.commit()
    conn.close()

def get_summary_by_category():
    conn = connect_db()
    c = conn.cursor()
    c.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category ORDER BY SUM(amount) DESC")
    result = c.fetchall()
    conn.close()
    return result

def get_summary_by_month():
    conn = connect_db()
    c = conn.cursor()
    c.execute("""
        SELECT SUBSTR(date, 1, 7) AS month, SUM(amount)
        FROM expenses
        GROUP BY month
        ORDER BY month DESC
    """)
    result = c.fetchall()
    conn.close()
    return result

def filter_expenses(date=None, category=None):
    conn = connect_db()
    c = conn.cursor()
    query = "SELECT * FROM expenses WHERE 1=1"
    params = []
    if date:
        query += " AND date = ?"
        params.append(date)
    if category:
        query += " AND category LIKE ?"
        params.append(f"%{category}%")
    c.execute(query, params)
    rows = c.fetchall()
    conn.close()
    return rows
