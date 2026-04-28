import psycopg2
from psycopg2 import sql

conn = psycopg2.connect(
    dbname="bincom_db",
    user="postgres",
    password="skoolmedia",
    host="localhost",
    port="5432"
)
cur = conn.cursor()

cur.execute("""
    CREATE TABLE IF NOT EXISTS todos (
        id SERIAL PRIMARY KEY,
        task TEXT NOT NULL,
        done BOOLEAN DEFAULT FALSE,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
""")
conn.commit()


def add_task(task):
    cur.execute("INSERT INTO todos (task) VALUES (%s)", (task,))
    conn.commit()
    print(f"  Added: '{task}'")


def view_tasks():
    cur.execute("SELECT id, task, done FROM todos ORDER BY id")
    rows = cur.fetchall()
    if not rows:
        print("  No tasks found.")
        return
    print("\n  ID | Done | Task")
    print("  " + "-" * 30)
    for row in rows:
        status = "✓" if row[2] else "✗"
        print(f"  {row[0]:<3}| [{status}]  | {row[1]}")

def mark_done(task_id):
    cur.execute("UPDATE todos SET done = TRUE WHERE id = %s", (task_id,))
    conn.commit()
    print(f"  Task {task_id} marked as done.")

def delete_task(task_id):
    cur.execute("DELETE FROM todos WHERE id = %s", (task_id,))
    conn.commit()
    print(f"  Task {task_id} deleted.")


if __name__ == "__main__":
    print("=== To-Do List App ===\n")

    add_task("Complete assignment 2")
    add_task("Push code to GitHub")
    add_task("Go to the gym")
    add_task("Clean the house")
    add_task("Watch a movie")

    print("\nAll tasks:")
    view_tasks()

    mark_done(1)

    print("\nAfter marking task 1 done:")
    view_tasks()

    delete_task(3)

    print("\nAfter deleting task 3:")
    view_tasks()

    cur.close()
    conn.close()
