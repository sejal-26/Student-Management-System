


import sqlite3 # Python module that allows us to connect to an SQLite database and execute SQL queries.

import hashlib
import secrets

# ------------------- CREATE TABLE ------------------------
def create_table():
    conn = sqlite3.connect("student.db")  # connects Python to a database
    cursor = conn.cursor()  # A cursor is used to execute SQL queries on the database.

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            student_id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            branch TEXT NOT NULL,
            semester INTEGER NOT NULL
        )
    """)

    conn.commit() # save changes
    conn.close()

if __name__ == "__main__":
    create_table()

# ---------------------------- ADD STUDENT --------------------------------
def add_student(student_id,name,email,branch,semester):
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()
    # execute() function accepts two arguments: cursor.execute(sql_query, values)
    cursor.execute("""
                   INSERT INTO students
                   (student_id,name,email,branch,semester)
                   VALUES (?,?,?,?,?)
    """,(student_id, name, email, branch, semester))
    
    conn.commit()
    conn.close()
    
    
# ----------------------GET ALL STUDENT-----------------------------
def get_all_students():
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()
    
    cursor.execute("""
                   SELECT * FROM students
                   """)
    
    students = cursor.fetchall()
    conn.close()
    return students

# ------------------- UPDATE STUDENT-------------------------------
    
def update_student(student_id, name, email, branch, semester):
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()
    
    cursor.execute("""
                   UPDATE students
                   SET name= ?, email = ?, branch = ?, semester = ?
                   WHERE student_id = ?
                   """, (name,email,branch,semester,student_id))
    conn.commit()
    conn.close()
    
    

# ---------------------DELETE STUDENT---------------------------
def delete_student(student_id):
    conn = sqlite3.connect("student.db")
    conn.execute("PRAGMA foreign_keys = ON")
    cursor = conn.cursor()

    try:
        # Delete student's attendance records
        cursor.execute(
            "DELETE FROM attendance WHERE student_id = ?",
            (student_id,)
        )

        # Delete student's marks records
        cursor.execute(
            "DELETE FROM marks WHERE student_id = ?",
            (student_id,)
        )

        # Delete student's login account
        cursor.execute(
            "DELETE FROM users WHERE student_id = ?",
            (student_id,)
        )

        # Finally, delete the student
        cursor.execute(
            "DELETE FROM students WHERE student_id = ?",
            (student_id,)
        )

        cnt = cursor.rowcount
        conn.commit()
        return cnt

    except sqlite3.Error:
        conn.rollback()
        raise

    finally:
        conn.close()

# -----------------------USERS TABLE ----------------------------------
def users_table():
    conn = sqlite3.connect("student.db")
    conn.execute("PRAGMA foreign_keys = ON")
    cursor = conn.cursor()
    
    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS users(
                                user_id INTEGER PRIMARY KEY,
                                username TEXT NOT NULL UNIQUE,
                                password_hash TEXT NOT NULL,
                                role TEXT NOT NULL CHECK(role IN('admin','student')),
                                student_id TEXT,
                                FOREIGN KEY (student_id) REFERENCES students(student_id)
                                 
                    );
    """)
    conn.commit()
    conn.close()
    
 # ------------------ HASH PASS -------------------------
def hash_password(password):
    salt = secrets.token_hex(16)

    password_hash = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode(),
        salt.encode(),
        100000
    )

    return salt + password_hash.hex()

def verify_password(password, stored_password):
    salt = stored_password[:32]
    original_hash = stored_password[32:]

    new_hash = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode(),
        salt.encode(),
        100000
    )

    return new_hash.hex() == original_hash

# ---------------- CHANGE STUDENT PASSWORD -------------------------

def change_student_password(student_id, current_password, new_password):
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT password_hash
        FROM users
        WHERE student_id = ? AND role = 'student'
    """, (student_id,))

    result = cursor.fetchone()

    if result is None:
        conn.close()
        return False

    stored_password = result[0]

    if not verify_password(current_password, stored_password):
        conn.close()
        return False

    new_password_hash = hash_password(new_password)

    cursor.execute("""
        UPDATE users
        SET password_hash = ?
        WHERE student_id = ? AND role = 'student'
    """, (new_password_hash, student_id))

    conn.commit()
    conn.close()

    return True

# ------------------------- CREATE ADMIN -----------------------------

def create_admin(username, password):
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()
    
    password_hash = hash_password(password)
    
    cursor.execute("""
                   INSERT INTO users (username,password_hash,role)
                   VALUES(?,?,?)
                   """, (username,password_hash,"admin"))
    
    conn.commit()
    conn.close()
    
    
# ----------------- ADMIN EXISTS----------------------------------

def admin_exists():
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM users
        WHERE role = 'admin'
    """)

    result = cursor.fetchone()

    conn.close()

    return result is not None

# ----------------------------------- LOGIN ADMIN---------------------------------

def login_admin(username,password):
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()
    
    cursor.execute("""
                   SELECT password_hash, role
                   FROM users
                   WHERE username = ?
                   """,(username,))
    
    result = cursor.fetchone()
    conn.close()
    
    # Check if username exists
    if result is None:
        return False

    stored_password = result[0]
    role = result[1]

    # Verify entered password
    if verify_password(password, stored_password):
        return role

    return False

#---------------------STUDENT ACCOUNT-----------------------

def student_account(student_id,password):
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()
    
    cursor.execute("""
                    SELECT student_id FROM students
                    WHERE student_id = ?
                   """,(student_id,))
    result = cursor.fetchone()
    
    if result is None:
        conn.close()
        return False
    else:
        username = student_id
        password_hash = hash_password(password)
        role = "student"
        
        try:
            cursor.execute("""
                   INSERT INTO users(username,password_hash,role,student_id)
                   VALUES(?,?,?,?)
                   """,(username,password_hash,role,student_id))
        
            conn.commit()
            return True
        
        except sqlite3.IntegrityError:
            return False

        finally:
            conn.close()
            
# -------------------------------LOGIN STUDENT------------------------------------
            
def login_student(student_id, password):
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()
    
    cursor.execute("""
    SELECT password_hash, role
    FROM users
    WHERE student_id = ?
                  """, (student_id,))
    
    result = cursor.fetchone()
    conn.close()
    if result is None:
        return False
    stored_password = result[0]
    role = result[1]
    if verify_password(password, stored_password) and role == "student":
        return role

    return False
    
#-------------------------- GET STUDENT BY ID ----------------------------------------  

def get_student_by_id(student_id):
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM students
        WHERE student_id = ?
    """, (student_id,))

    result = cursor.fetchone()

    conn.close()

    return result


# ------------------ update_student_profile --------------------
def update_student_profile(student_id, name, email):
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    try:
        cursor.execute("""
            UPDATE students
            SET name = ?, email = ?
            WHERE student_id = ?
        """, (name, email, student_id))

        conn.commit()
        return cursor.rowcount > 0

    except sqlite3.IntegrityError:
        return False

    finally:
        conn.close()

# ------------------------------ ATTENDANCE TABLE-----------------------------------------

def attendance_table():
    conn = sqlite3.connect("student.db")
    conn.execute("PRAGMA foreign_keys = ON")
    cursor = conn.cursor()
# autoinc = generate unique att id whenever a new record is inserted
    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS attendance(
                       attendance_id INTEGER PRIMARY KEY AUTOINCREMENT,  
                       student_id TEXT NOT NULL,
                       attendance_date TEXT NOT NULL,
                       status TEXT NOT NULL check(status IN('Present','Absent')),
                       UNIQUE(student_id, attendance_date),
                       FOREIGN KEY(student_id) REFERENCES students(student_id)
                   )
                   """)
    conn.commit()
    conn.close()
    
    
# ----- MARK ATTENDANCE-------

def mark_attendance(student_id,attendance_date,status):
    conn = sqlite3.connect("student.db")
    conn.execute("PRAGMA foreign_keys = ON")
    cursor = conn.cursor()
    
    try:
        cursor.execute("""
                       INSERT INTO attendance(student_id,attendance_date,status)
                       VALUES(?,?,?)
                       """,(student_id,attendance_date,status))
        conn.commit()
        return True
    
    except sqlite3.IntegrityError:
        return False
    
    finally:
        conn.close()
    
# -----------GET ATTENDANCE-----------------

# retrives everyones attendance
def get_attendance():
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()
    
    cursor.execute("""
                   SELECT * FROM attendance
                   ORDER BY attendance_date DESC
                   """)
    result = cursor.fetchall()
    conn.close()
    
    return result

# ---------------- UPDATE ATTENDANCE -------------------------

def update_attendance(attendance_id, status):

    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    try:
        cursor.execute("""
            UPDATE attendance
            SET status = ?
            WHERE attendance_id = ?
        """, (status, attendance_id))

        conn.commit()

        return cursor.rowcount > 0

    finally:
        conn.close()
        
# ---------------- DELETE ATTENDANCE -------------------------

def delete_attendance(attendance_id):

    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM attendance
        WHERE attendance_id = ?
    """, (attendance_id,))

    conn.commit()

    result = cursor.rowcount > 0

    conn.close()

    return result

# ------------ student access to attendance----------------

# particular student att
def get_student_attendance(student_id):
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()
    
    cursor.execute("""
                   SELECT * FROM attendance
                   WHERE student_id = ?
                   ORDER BY attendance_date DESC
                   """,(student_id,))
    
    result = cursor.fetchall()
    conn.close()
    
    return result


# ----------------------MARKS TABLE------------------------

def marks_table():
    conn = sqlite3.connect("student.db")
    conn.execute("PRAGMA foreign_keys = ON")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS marks(
            marks_id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL,
            subject TEXT NOT NULL,
            semester INTEGER NOT NULL,
            marks_obtained INTEGER NOT NULL,
            total_marks INTEGER NOT NULL,
            CHECK(marks_obtained >= 0),
            CHECK(total_marks > 0),
            CHECK(marks_obtained <= total_marks),
            UNIQUE(student_id, subject, semester),
            FOREIGN KEY(student_id) REFERENCES students(student_id)
        )
    """)

    conn.commit()
    conn.close()
    

#------------------------ADD MARKS----------------------------


def add_marks(student_id, subject, semester, marks_obtained, total_marks):

    conn = sqlite3.connect("student.db")
    conn.execute("PRAGMA foreign_keys = ON")
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO marks(
                student_id, subject, semester,
                marks_obtained, total_marks
            )
            VALUES (?, ?, ?, ?, ?)
        """, (student_id, subject, semester, marks_obtained, total_marks))

        conn.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conn.close()

# ----------------get marks of all students-------------------

def get_all_marks():
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM marks
        ORDER BY semester, student_id
    """)

    result = cursor.fetchall()
    conn.close()

    return result

# ---------------- UPDATE STUDENT MARKS -------------------------

def update_marks(marks_id, marks_obtained, total_marks):

    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    try:
        cursor.execute("""
            UPDATE marks
            SET marks_obtained = ?, total_marks = ?
            WHERE marks_id = ?
        """, (marks_obtained, total_marks, marks_id))

        conn.commit()

        return cursor.rowcount > 0

    except sqlite3.IntegrityError:
        return False

    finally:
        conn.close()
        
# ---------------- DELETE STUDENT MARKS -------------------------

def delete_marks(marks_id):

    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM marks
        WHERE marks_id = ?
    """, (marks_id,))

    conn.commit()

    result = cursor.rowcount > 0

    conn.close()

    return result
# ------------students can see their own marks----------------------

def get_student_marks(student_id):
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM marks
        WHERE student_id = ?
        ORDER BY semester, subject
    """, (student_id,))

    result = cursor.fetchall()
    conn.close()

    return result

# ===================== DASHBOARD===========================

def get_dashboard_stats():
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM students")
    total_students = cursor.fetchone()[0]    # fetchone() returns a row, such as (10,). [0] extracts the number 10.

    cursor.execute("SELECT COUNT(DISTINCT branch) FROM students")
    total_branches = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(DISTINCT semester) FROM students")
    total_semesters = cursor.fetchone()[0]

    conn.close()

    return total_students, total_branches, total_semesters


# ---------------BRANCH DISTRIBUTION----------------------

def get_branch_distribution():
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT branch, COUNT(*)
        FROM students
        GROUP BY branch
        ORDER BY branch
    """)

    result = cursor.fetchall()
    conn.close()

    return result



# --------------------  SEMESTER DISTRIBUTION----------------------------


def get_semester_distribution():
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT semester, COUNT(*)
        FROM students
        GROUP BY semester
        ORDER BY semester
    """)

    result = cursor.fetchall()
    conn.close()

    return result



#-----------attendance stastics across entire clg------------


def get_attendance_stats():
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            COUNT(*),
            SUM(CASE WHEN status = 'Present' THEN 1 ELSE 0 END),
            SUM(CASE WHEN status = 'Absent' THEN 1 ELSE 0 END)
        FROM attendance
    """)

    result = cursor.fetchone()
    conn.close()

    total_records = result[0]
    present_count = result[1] or 0
    absent_count = result[2] or 0

    if total_records > 0:
        percentage = (present_count / total_records) * 100
    else:
        percentage = 0

    return total_records, present_count, absent_count, percentage


# ------------college-wide academic performance statistics------------------

def get_marks_stats():
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            COUNT(*),
            AVG(
                CAST(marks_obtained AS REAL) * 100 / total_marks
            ),
            MAX(
                CAST(marks_obtained AS REAL) * 100 / total_marks
            ),
            MIN(
                CAST(marks_obtained AS REAL) * 100 / total_marks
            )
        FROM marks
    """)

    result = cursor.fetchone()
    conn.close()

    total_records = result[0]
    average_percentage = result[1] or 0
    highest_percentage = result[2] or 0
    lowest_percentage = result[3] or 0

    return (
        total_records,
        average_percentage,
        highest_percentage,
        lowest_percentage
    )



