import sqlite3

# Connect to the database
conn = sqlite3.connect("expenses.db")
c = conn.cursor()

# Fetch all rows
c.execute("SELECT * FROM expenses")
rows = c.fetchall()

# Print data in a clean format
print("\n💾 Saved Expense Entries:\n")
print("ID | Amount | Date | Note | Category")
print("------------------------------------------")
for r in rows:
    print(f"{r[0]} | ₹{r[1]:.2f} | {r[2]} | {r[3]} | {r[4]}")

conn.close()
