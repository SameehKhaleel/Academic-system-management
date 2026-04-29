import sqlite3
from datetime import datetime


class Student:
    def __init__(self, student_id, name, email):
        self.student_id = student_id
        self.name = name
        self.email = email

    def display_info(self):
        print(f"ID: {self.student_id}, Name: {self.name}, Email: {self.email}")


class Course:
    def __init__(self, course_id, name, credits):
        self.course_id = course_id
        self.name = name
        self.credits = credits

    def display_info(self):
        print(f"ID: {self.course_id}, Name: {self.name}, Credits: {self.credits}")


class DatabaseManager:
    def __init__(self, db_name="academic_system.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_tables()

    def create_tables(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            student_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL
        )""")

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS courses (
            course_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            credits INTEGER NOT NULL
        )""")

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS marks (
            mark_id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER,
            course_id INTEGER,
            score INTEGER,
            date_recorded TEXT,
            FOREIGN KEY(student_id) REFERENCES students(student_id),
            FOREIGN KEY(course_id) REFERENCES courses(course_id)
        )""")

        self.conn.commit()

    def add_student(self, name, email):
        try:
            self.cursor.execute(
                "INSERT INTO students (name, email) VALUES (?, ?)", (name, email)
            )
            self.conn.commit()
            print("Student added successfully.")
        except:
            print("Error adding student.")

    def add_course(self, name, credits):
        try:
            self.cursor.execute(
                "INSERT INTO courses (name, credits) VALUES (?, ?)", (name, credits)
            )
            self.conn.commit()
            print("Course added successfully.")
        except:
            print("Error adding course.")

    def get_all_students(self):
        self.cursor.execute("SELECT * FROM students")
        return self.cursor.fetchall()

    def get_all_courses(self):
        self.cursor.execute("SELECT * FROM courses")
        return self.cursor.fetchall()

    def add_mark(self, student_id, course_id, score):
        self.cursor.execute(
            "INSERT INTO marks (student_id, course_id, score, date_recorded) VALUES (?, ?, ?, ?)",
            (student_id, course_id, score, datetime.now().date())
        )
        self.conn.commit()
        print("Mark added.")

    def get_marks(self, student_id):
        self.cursor.execute("""
        SELECT courses.name, courses.credits, marks.score
        FROM marks
        JOIN courses ON marks.course_id = courses.course_id
        WHERE marks.student_id=?
        """, (student_id,))
        return self.cursor.fetchall()

    def close(self):
        self.conn.close()


# 🔥 الجزء المهم (التشغيل)
if __name__ == "__main__":
    print("START PROGRAM\n")

    db = DatabaseManager()

    print("--- Adding Students ---")
    db.add_student("Ahmad", "ahmad@example.com")
    db.add_student("Ali", "ali@example.com")

    print("\n--- Adding Courses ---")
    db.add_course("Math", 3)
    db.add_course("Physics", 4)

    print("\n--- All Students ---")
    students = db.get_all_students()
    for s in students:
        print(s)

    print("\n--- All Courses ---")
    courses = db.get_all_courses()
    for c in courses:
        print(c)

    print("\n--- Adding Marks ---")
    db.add_mark(1, 1, 85)
    db.add_mark(1, 2, 90)

    print("\n--- Marks for Student 1 ---")
    marks = db.get_marks(1)
    for m in marks:
        print(m)

    db.close()