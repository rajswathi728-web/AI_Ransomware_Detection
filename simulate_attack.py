import sqlite3
from datetime import datetime

# Ensure database and table exist
conn = sqlite3.connect("hospital.db")
c = conn.cursor()

c.execute('''
CREATE TABLE IF NOT EXISTS patients (
    id INTEGER PRIMARY KEY,
    name TEXT,
    diagnosis TEXT,
    record_modified_at TEXT
)
''')

# Insert dummy data if table is empty
c.execute("INSERT OR IGNORE INTO patients (id, name, diagnosis, record_modified_at) VALUES (1, 'John Doe', 'Flu', '2026-03-13 10:00')")
conn.commit()

# Now simulate unauthorized modification
c.execute("""
UPDATE patients
SET diagnosis = 'Malware Infection', record_modified_at = ?
WHERE id = 1
""", (datetime.now().strftime("%Y-%m-%d %H:%M"),))

conn.commit()
conn.close()
print("⚠️ Simulated unauthorized change in hospital database!")