import psycopg2
import re


conn = psycopg2.connect(
    dbname="bincom_db",
    user="postgres",
    password="skoolmedia",
    host="localhost",
    port="5432"
)
cur = conn.cursor()


cur.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id SERIAL PRIMARY KEY,
        name TEXT NOT NULL,
        age INTEGER,
        course TEXT
    )
""")
conn.commit()
print("✔ Table 'students' ready.")

# INSERT (Create)
cur.execute("""
    INSERT INTO students (name, age, course)
    VALUES (%s, %s, %s)
""", ("Sagbodje Ogheneriode", 21, "Computer Engineering"))
cur.execute("""
    INSERT INTO students (name, age, course)
    VALUES (%s, %s, %s)
""", ("Adebayo Oluwatobi", 22, "Electrical Engineering"))
cur.execute("""
    INSERT INTO students (name, age, course)
    VALUES (%s, %s, %s)
""", ("Eze Chidimma", 20, "Mechanical Engineering"))
cur.execute("""
    INSERT INTO students (name, age, course)
    VALUES (%s, %s, %s)
""", ("Okoro Chinedu", 23, "Civil Engineering"))
cur.execute("""
    INSERT INTO students (name, age, course)
    VALUES (%s, %s, %s)
""", ("Ibrahim Fatima", 21, "Chemical Engineering"))
conn.commit()
print("✔ Inserted 5 students.")

# SELECT (Read)
cur.execute("SELECT * FROM students")
rows = cur.fetchall()
print("\n── All Students ──")
for row in rows:
    print(f"  {row}")

# UPDATE
cur.execute("UPDATE students SET age = %s WHERE name = %s", (22, "Sagbodje Ogheneriode"))
conn.commit()
print("\n✔ Updated Sagbodje Ogheneriode's age to 22.")

# READ again
cur.execute("SELECT * FROM students WHERE name = %s", ("Sagbodje Ogheneriode",))
print("  Updated record:", cur.fetchone())

# DELETE
cur.execute("DELETE FROM students WHERE name = %s", ("Adebayo Oluwatobi",))
conn.commit()
print("\n✔ Deleted Adebayo Oluwatobi.")

cur.execute("SELECT * FROM students")
print("  Remaining students:", cur.fetchall())


#PART B — BABY NAMES FROM HTML → POSTGRES


# Create baby_names table
cur.execute("""
    CREATE TABLE IF NOT EXISTS baby_names (
        id SERIAL PRIMARY KEY,
        name TEXT UNIQUE NOT NULL
    )
""")
conn.commit()
print("\nTable 'baby_names' ready.")

with open("baby2008.html", "r") as f:
    html = f.read()

raw_names = re.findall(r"<td>([A-Z][a-z]+)</td>", html)

seen = set()
unique_names = []
for name in raw_names:
    if name not in seen:
        seen.add(name)
        unique_names.append(name)

print(f"Extracted {len(unique_names)} unique baby names from HTML.")
print(f"  Sample: {unique_names[:10]}")

for name in unique_names:
    cur.execute("""
        INSERT INTO baby_names (name) VALUES (%s)
        ON CONFLICT (name) DO NOTHING
    """, (name,))
conn.commit()
print(f"✔ Saved {len(unique_names)} names to 'baby_names' table.")

cur.execute("SELECT COUNT(*) FROM baby_names")
count = cur.fetchone()[0]
print(f"  Total rows in baby_names table: {count}")

cur.close()
conn.close()
print("\nDone. Connection closed.")
