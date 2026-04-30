import sqlite3
from datetime import date

# ── Database Setup ──────────────────────────
def init_db():
    conn = sqlite3.connect("attendance.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            roll_no TEXT UNIQUE NOT NULL
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            roll_no TEXT NOT NULL,
            date TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

# ── Add Student ──────────────────────────────
def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    conn = sqlite3.connect("attendance.db")
    cur = conn.cursor()
    try:
        cur.execute("INSERT INTO students (name, roll_no) VALUES (?, ?)", (name, roll))
        conn.commit()
        print(f"✅ Student '{name}' added successfully!")
    except sqlite3.IntegrityError:
        print("❌ Roll number already exists!")
    conn.close()

# ── Mark Attendance ──────────────────────────
def mark_attendance():
    conn = sqlite3.connect("attendance.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM students")
    students = cur.fetchall()
    if not students:
        print("❌ No students found. Please add students first.")
        conn.close()
        return
    today = str(date.today())
    print(f"\n📅 Marking attendance for {today}")
    for student in students:
        print(f"\nStudent: {student[1]} (Roll: {student[2]})")
        status = input("Present (P) or Absent (A)? ").upper()
        if status not in ["P", "A"]:
            status = "A"
        cur.execute("INSERT INTO attendance (roll_no, date, status) VALUES (?, ?, ?)",
                    (student[2], today, status))
    conn.commit()
    print("✅ Attendance marked successfully!")
    conn.close()

# ── View Attendance ──────────────────────────
def view_attendance():
    conn = sqlite3.connect("attendance.db")
    cur = conn.cursor()
    cur.execute("""
        SELECT s.name, a.roll_no, a.date, a.status
        FROM attendance a
        JOIN students s ON a.roll_no = s.roll_no
        ORDER BY a.date DESC
    """)
    records = cur.fetchall()
    if not records:
        print("❌ No attendance records found.")
    else:
        print("\n📋 Attendance Records:")
        print("-" * 50)
        print(f"{'Name':<20} {'Roll':<10} {'Date':<12} {'Status'}")
        print("-" * 50)
        for r in records:
            status = "✅ Present" if r[3] == "P" else "❌ Absent"
            print(f"{r[0]:<20} {r[1]:<10} {r[2]:<12} {status}")
    conn.close()

# ── View All Students ────────────────────────
def view_students():
    conn = sqlite3.connect("attendance.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM students")
    students = cur.fetchall()
    if not students:
        print("❌ No students added yet.")
    else:
        print("\n👥 Student List:")
        print("-" * 35)
        print(f"{'Name':<20} {'Roll No'}")
        print("-" * 35)
        for s in students:
            print(f"{s[1]:<20} {s[2]}")
    conn.close()

# ── Main Menu ────────────────────────────────
def main():
    init_db()
    while True:
        print("\n===== Smart Attendance System =====")
        print("1. Add Student")
        print("2. Mark Attendance")
        print("3. View Attendance")
        print("4. View All Students")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ")
        if choice == "1":
            add_student()
        elif choice == "2":
            mark_attendance()
        elif choice == "3":
            view_attendance()
        elif choice == "4":
            view_students()
        elif choice == "5":
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice. Try again.")

if __name__ == "__main__":
    main()