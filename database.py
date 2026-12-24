
import sqlite3


class StudentDatabase:

    def __init__(self, db_path="student_grading.db"):
        self.db_path = db_path
        self.create_database()

    def connect(self):
        db = sqlite3.connect(self.db_path)
        db.row_factory = sqlite3.Row
        db.execute("PRAGMA foreign_keys = ON")
        return db

    def create_database(self):
        with self.connect() as db:

            db.execute("""
                CREATE TABLE IF NOT EXISTS academic_sessions (
                    session_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    session_name TEXT NOT NULL UNIQUE,
                    is_active INTEGER DEFAULT 0
                )
            """)

            db.execute("""
                CREATE TABLE IF NOT EXISTS terms (
                    term_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    session_id INTEGER NOT NULL,
                    term_name TEXT NOT NULL,
                    FOREIGN KEY(session_id)
                    REFERENCES academic_sessions(session_id),
                    UNIQUE(session_id, term_name)
                )
            """)

            db.execute("""
                CREATE TABLE IF NOT EXISTS students (
                    student_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    admission_number TEXT NOT NULL UNIQUE,
                    full_name TEXT NOT NULL,
                    is_active INTEGER DEFAULT 1
                )
            """)

            db.execute("""
                CREATE TABLE IF NOT EXISTS subjects (
                    subject_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    subject_name TEXT NOT NULL UNIQUE
                )
            """)

            db.execute("""
                CREATE TABLE IF NOT EXISTS term_subjects (
                    term_subject_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    term_id INTEGER NOT NULL,
                    subject_id INTEGER NOT NULL,
                    subject_name TEXT NOT NULL,
                    FOREIGN KEY(term_id)
                    REFERENCES terms(term_id),
                    FOREIGN KEY(subject_id)
                    REFERENCES subjects(subject_id),
                    UNIQUE(term_id, subject_id)
                )
            """)

            db.execute("""
                CREATE TABLE IF NOT EXISTS scores (
                    score_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    student_id INTEGER NOT NULL,
                    term_subject_id INTEGER NOT NULL,
                    ca1 REAL CHECK(ca1 BETWEEN 0 AND 20),
                    ca2 REAL CHECK(ca2 BETWEEN 0 AND 20),
                    exam REAL CHECK(exam BETWEEN 0 AND 60),
                    FOREIGN KEY(student_id)
                    REFERENCES students(student_id),
                    FOREIGN KEY(term_subject_id)
                    REFERENCES term_subjects(term_subject_id),
                    UNIQUE(student_id, term_subject_id)
                )
            """)


if __name__ == "__main__":
    database = StudentDatabase()
    print("Database created successfully!")
