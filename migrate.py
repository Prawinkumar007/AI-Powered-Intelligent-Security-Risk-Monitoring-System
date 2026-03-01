import sqlite3

conn = sqlite3.connect("ai_security.db")
try:
    conn.execute("ALTER TABLE sales ADD COLUMN region TEXT")
    conn.execute("UPDATE sales SET region = 'North'")
    conn.commit()
    print("Migration: added region column to sales")
except sqlite3.OperationalError as e:
    if "duplicate column" in str(e).lower():
        print("Column already exists, skipping.")
    else:
        raise
conn.close()
print("Done!")
