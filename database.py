
import sqlite3

def connect_db():
    conn = sqlite3.connect("grievance.db")
    return conn


def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS grievances (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT,
            category TEXT,
            subject TEXT,
            description TEXT,
            status TEXT DEFAULT 'Pending'
        )
    """)

    conn.commit()
    conn.close()


def add_grievance(name, email, category, subject, description):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO grievances
        (name, email, category, subject, description)
        VALUES (?, ?, ?, ?, ?)
    """, (name, email, category, subject, description))

    conn.commit()
    conn.close()


def get_grievances():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM grievances")
    data = cursor.fetchall()

    conn.close()
    return data


def update_status(grievance_id, status):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE grievances
        SET status = ?
        WHERE id = ?
    """, (status, grievance_id))

    conn.commit()
    conn.close()


create_table()
