



import streamlit as st
import pandas as pd
import sqlite3

from pdf_reports import (
    generate_student_pdf,
    generate_attendance_pdf,
    generate_marks_pdf
)

from database import (
    create_table, add_student, get_all_students, update_student, delete_student,
    users_table, create_admin, admin_exists, login_admin, student_account, login_student,
    get_student_by_id, attendance_table, mark_attendance, get_attendance,
    get_student_attendance, add_marks, marks_table, get_all_marks,
    get_student_marks, get_dashboard_stats, get_branch_distribution,
    get_semester_distribution, get_attendance_stats, get_marks_stats,change_student_password,update_marks,delete_marks,
    update_attendance,delete_attendance,update_student_profile
)
# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Student Management System",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM UI THEME ----------------

st.markdown("""
<style>
:root { --page:#E8EDF2; --surface:#F4F7F7; --surface-soft:#E8EDF2; --teal:#0E625D; --teal-deep:#084E4A; --teal-soft:#DDEFEA; --mint:#A9D4C6; --gold:#E8B44F; --ink:#183B39; --muted:#71827F; --line:#D5E0DF; }
.stApp, [data-testid="stAppViewContainer"] { background:radial-gradient(ellipse at 90% 0%,rgba(169,212,198,.42),transparent 28%),#F4F5EC; color:var(--ink); }
.block-container { max-width:1480px; padding-top:1.35rem; padding-bottom:3rem; }
[data-testid="stHeader"] { background:rgba(244,245,236,.92); }
h1,h2,h3,h4 { color:var(--teal-deep)!important; font-weight:750!important; letter-spacing:-.025em; }
h1 { margin-bottom:.35rem; }
p,label,[data-testid="stMarkdownContainer"] { color:#345451; }
[data-testid="stCaptionContainer"] p { color:var(--muted)!important; font-size:.9rem; }
hr { border-color:var(--line)!important; margin:1.25rem 0; }
[data-testid="stSidebar"],[data-testid="stSidebar"]>div { background:linear-gradient(165deg,#0B5A55 0%,#084B48 100%); }
[data-testid="stSidebar"] { border-right:1px solid #0A504B; }
[data-testid="stSidebar"] h1,[data-testid="stSidebar"] h2,[data-testid="stSidebar"] h3,[data-testid="stSidebar"] p,[data-testid="stSidebar"] label,[data-testid="stSidebar"] span,[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p { color:#F2FAF7!important; }
[data-testid="stSidebar"] [role="radiogroup"] { gap:.35rem; }
[data-testid="stSidebar"] [role="radiogroup"] label { background:transparent; border:1px solid transparent; border-radius:11px; padding:.55rem .7rem; transition:.18s ease; }
[data-testid="stSidebar"] [role="radiogroup"] label:hover { background:rgba(255,255,255,.1); border-color:rgba(255,255,255,.16); }
div[data-testid="stRadio"]:has(input[type="radio"])>div[role="radiogroup"] { display:flex; flex-wrap:wrap; gap:.5rem; padding:.48rem; background:#E5ECE8; border:1px solid #D5E0DA; border-radius:14px; width:fit-content; max-width:100%; }
div[data-testid="stRadio"]:has(input[type="radio"])>div[role="radiogroup"]>label { background:transparent; border:1px solid transparent; border-radius:10px; padding:.55rem 1rem; min-height:2.65rem; transition:.18s ease; }
div[data-testid="stRadio"]:has(input[type="radio"])>div[role="radiogroup"]>label:hover { background:#D7E6E0; }
div[data-testid="stRadio"]:has(input[type="radio"])>div[role="radiogroup"]>label:has(input:checked) { background:var(--teal); border-color:var(--teal); box-shadow:0 5px 13px rgba(14,98,93,.19); }
div[data-testid="stRadio"]:has(input[type="radio"])>div[role="radiogroup"]>label:has(input:checked) p { color:#fff!important; font-weight:700; }
[data-testid="stMetric"] { background:linear-gradient(145deg,#fff,#F5F9F7); border:1px solid #DDE7E3; border-top:3px solid var(--teal); border-radius:17px; padding:1rem 1.15rem; min-height:108px; box-shadow:0 9px 24px rgba(15,69,62,.08); }
[data-testid="stMetricLabel"],[data-testid="stMetricLabel"] p { color:var(--muted)!important; font-weight:650!important; }
[data-testid="stMetricValue"] { color:var(--teal-deep)!important; font-size:1.8rem; font-weight:760!important; }
div[data-testid="stHorizontalBlock"]:has([data-testid="stMetric"])>div:nth-child(2) [data-testid="stMetric"] { border-top-color:#5A9C87; }
div[data-testid="stHorizontalBlock"]:has([data-testid="stMetric"])>div:nth-child(3) [data-testid="stMetric"] { border-top-color:var(--gold); }
div[data-testid="stHorizontalBlock"]:has([data-testid="stMetric"])>div:nth-child(4) [data-testid="stMetric"] { border-top-color:#8FB7B1; }
[data-testid="stVerticalBlockBorderWrapper"],[data-testid="stForm"],[data-testid="stExpander"] { background:#F4F7F7; border:1px solid #D8E2E0; border-radius:17px; box-shadow:8px 8px 20px rgba(140,153,160,.18),-7px -7px 18px rgba(255,255,255,.82); }
[data-testid="stForm"] { padding:1rem 1.1rem; }
[data-testid="stAlert"] { border-radius:11px; border:1px solid rgba(14,98,93,.14); }
.stTextInput input,.stNumberInput input,.stDateInput input,.stTextArea textarea { background:#E9EEF1!important; color:var(--ink)!important; border:1px solid #DDE4E7!important; border-radius:12px!important; box-shadow:inset 3px 3px 7px rgba(130,145,154,.17),inset -3px -3px 7px rgba(255,255,255,.85); }
.stTextInput input:focus,.stNumberInput input:focus,.stDateInput input:focus,.stTextArea textarea:focus { border-color:#4DACA0!important; box-shadow:0 0 0 1px #4DACA0!important; }
.stSelectbox div[data-baseweb="select"]>div,.stMultiSelect div[data-baseweb="select"]>div { background:#E9EEF1; color:var(--ink); border-color:#DDE4E7; border-radius:11px; }
.stRadio label,.stCheckbox label { color:#345451!important; }
.stButton>button,.stFormSubmitButton>button { background:linear-gradient(110deg,#168A80,#0E625D); color:#fff!important; border:1px solid #0E625D; border-radius:11px; min-height:2.65rem; padding:.5rem 1.15rem; font-weight:700; transition:.18s ease; box-shadow:0 6px 15px rgba(14,98,93,.18); }
.stButton>button:hover,.stFormSubmitButton>button:hover { background:linear-gradient(110deg,#229D91,#11756E); border-color:#168A80; color:#fff!important; transform:translateY(-1px); }
.stButton>button:focus,.stFormSubmitButton>button:focus { box-shadow:0 0 0 2px rgba(22,138,128,.24); }
[data-testid="stDataFrame"],[data-testid="stTable"] { border:1px solid #D8E2DE; border-radius:13px; overflow:hidden; background:#fff; box-shadow:0 7px 20px rgba(15,69,62,.06); }
[data-testid="stVegaLiteChart"],[data-testid="stArrowVegaLiteChart"] { background:#fff; border:1px solid #DEE7E2; border-radius:16px; padding:.65rem; box-shadow:0 8px 22px rgba(15,69,62,.07); }
[data-testid="stVegaLiteChart"] svg text,[data-testid="stArrowVegaLiteChart"] svg text { fill:#54706B!important; }
.login-heading { text-align:center; padding:.4rem 0 1rem; }
.login-logo { display:grid; place-items:center; width:64px; height:64px; margin:0 auto .85rem; border-radius:50%; background:#E8EDF2; color:var(--teal); font-size:1.55rem; font-weight:800; box-shadow:7px 7px 16px rgba(140,153,160,.25),-7px -7px 16px rgba(255,255,255,.95); }
.login-heading h2 { margin:.15rem 0 .3rem; color:var(--teal-deep)!important; }
.login-heading p { color:var(--muted); margin:0; font-size:.92rem; }
.section-kicker { color:var(--teal); text-transform:uppercase; letter-spacing:.12em; font-size:.74rem; font-weight:800; text-align:center; }
.footer-note { color:var(--muted); text-align:center; font-size:.82rem; padding-top:1.2rem; }
::selection { background:rgba(22,138,128,.22); color:var(--teal-deep); }
@media(max-width:768px) { .block-container { padding:1rem 1rem 2rem; } [data-testid="stMetric"] { padding:.8rem; min-height:90px; } [data-testid="stMetricValue"] { font-size:1.4rem; } div[data-testid="stRadio"]:has(input[type="radio"])>div[role="radiogroup"] { width:100%; } }</style>
""", unsafe_allow_html=True)

# ---------------- DATABASE INITIALIZATION ----------------

create_table()
users_table()
attendance_table()
marks_table()

# ---------------- SESSION STATE ----------------

if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

# ---------------- SUCCESS MESSAGE HANDLING ----------------

def queue_message(message_type, message):
    st.session_state["_flash_message"] = (message_type, message)


def display_flash_message():
    message = st.session_state.pop("_flash_message", None)

    if message:
        message_type, message_text = message

        if message_type == "success":
            st.success(message_text)
        elif message_type == "warning":
            st.warning(message_text)
        elif message_type == "error":
            st.error(message_text)


display_flash_message()


# ---------------- LOGIN AND ADMIN SIGN UP ----------------

if not st.session_state["logged_in"]:

    left, center, right = st.columns([1, 1.45, 1])
    with center, st.container(border=True):
        st.markdown('<div class="login-heading"><div class="login-logo">S</div><div class="section-kicker">Student Management</div><h2>Welcome back</h2><p>Sign in to continue to your academic workspace.</p></div>', unsafe_allow_html=True)

        login_type = st.radio(
            "Sign in as",
            ["Admin", "Student"],
            horizontal=True,
            key="login_type"
        )

        if login_type == "Admin":

            # ---------------- ADMIN LOGIN ----------------

            with st.form("admin_login_form"):
                username = st.text_input("Username")
                password = st.text_input("Password", type="password")
                login = st.form_submit_button("Login as Admin", use_container_width=True)

            if login:
                result = login_admin(username.strip(), password)

                if result == "admin":
                    st.session_state["logged_in"] = True
                    st.session_state["role"] = result
                    queue_message("success", "Login successful!")
                    st.rerun()
                else:
                    st.error("Invalid username or password!")

            # ---------------- ADMIN SIGN UP ----------------

            st.markdown(
                '<p style="text-align:center; margin-top:1rem;">New user? <b>Sign Up</b> below.</p>',
                unsafe_allow_html=True
            )

            with st.expander("Sign Up as Admin", expanded=False):

                with st.form("admin_signup_form"):
                    new_username = st.text_input("Create Username")
                    new_password = st.text_input("Create Password", type="password")
                    confirm_password = st.text_input("Confirm Password", type="password")

                    signup = st.form_submit_button(
                        "Create Admin Account",
                        use_container_width=True
                    )

                if signup:
                    if new_username.strip() and new_password and confirm_password:

                        if new_password == confirm_password:
                            try:
                                create_admin(new_username.strip(), new_password)
                                queue_message("success", "Admin account created successfully! You can now log in.")
                                st.rerun()

                            except sqlite3.IntegrityError:
                                st.error("This username is already registered!")

                        else:
                            st.error("Passwords do not match!")

                    else:
                        st.warning("Please fill all fields!")

        else:

            # ---------------- STUDENT LOGIN ----------------

            with st.form("student_login_form"):
                student_id_input = st.text_input("Student ID")
                password = st.text_input("Password", type="password")
                login = st.form_submit_button("Login as Student", use_container_width=True)

            if login:
                clean_student_id = student_id_input.strip()
                result = login_student(clean_student_id, password)

                if result == "student":
                    st.session_state["logged_in"] = True
                    st.session_state["role"] = result
                    st.session_state["student_id"] = clean_student_id
                    queue_message("success", "Student login successful!")
                    st.rerun()
                else:
                    st.error("Invalid Student ID or password!")

    st.markdown('<div class="footer-note">Student Management System · Secure student and admin access</div>', unsafe_allow_html=True)

# ------------------------------------ ADMIN DASHBOARD -------------------------------------

if st.session_state["logged_in"] and st.session_state.get("role") == "admin":
    st.title("Admin Dashboard")
    st.markdown("Welcome to the Student Management System, Admin!")

    st.sidebar.title("🎓 Admin Panel")
    st.sidebar.caption("Manage your institution")
    admin_page = st.radio(
        "Navigate",
        ["Dashboard", "Students", "Attendance", "Marks & Results"],
        horizontal=True,
        key="admin_navigation"
    )

    if admin_page == "Dashboard":
        st.header("Dashboard Overview")
        st.caption("A quick overview of student enrollment and academic performance.")

        total_students, total_branches, total_semesters = get_dashboard_stats()
        col1, col2, col3 = st.columns(3)
        col1.metric("Total Students", total_students)
        col2.metric("Total Branches", total_branches)
        col3.metric("Active Semesters", total_semesters)

        st.divider()
        #--------------------------STUDENT DISTRIBUTION------------------------------
        st.subheader("Student Distribution")
        chart_left, chart_right = st.columns(2)

        with chart_left:
            st.markdown("**Branch-wise Distribution**")
            branch_data = get_branch_distribution()
            if branch_data:
                branch_df = pd.DataFrame({
                    "Branch": [record[0] for record in branch_data],
                    "Students": [record[1] for record in branch_data]
                })
                st.bar_chart(branch_df, x="Branch", y="Students", color="#0E756D", use_container_width=True)
            else:
                st.info("No student records found.")

        with chart_right:
            st.markdown("**Semester-wise Distribution**")
            semester_data = get_semester_distribution()
            if semester_data:
                semester_df = pd.DataFrame({
                    "Semester": [str(record[0]) for record in semester_data],
                    "Students": [record[1] for record in semester_data]
                })
                st.bar_chart(semester_df, x="Semester", y="Students", color="#D7A544", use_container_width=True)
            else:
                st.info("No student records found.")

        st.divider()
        #-------------------------ATTENDANCE OVERVIEW-------------------------------
        st.subheader("Attendance Overview")
        total_records, present_count, absent_count, percentage = get_attendance_stats()
        a, b, c, d = st.columns(4)
        a.metric("Total Records", total_records)
        b.metric("Present", present_count)
        c.metric("Absent", absent_count)
        d.metric("Attendance", f"{percentage:.2f}%")

        st.divider()
        st.subheader("Academic Performance")
        total_records, average_percentage, highest_percentage, lowest_percentage = get_marks_stats()
        a, b, c, d = st.columns(4)
        a.metric("Marks Records", total_records)
        b.metric("Average", f"{average_percentage:.2f}%")
        c.metric("Highest", f"{highest_percentage:.2f}%")
        d.metric("Lowest", f"{lowest_percentage:.2f}%")

    elif admin_page == "Students":
        #-------------STUDENT MANAGEMENT-----------------------
        st.header("Student Management")
        st.caption("Create student accounts, register students, and manage their records.")

        with st.expander("Create Student Login Account", expanded=False):
            with st.form("student_account_form"):
                account_student_id = st.text_input("Student ID", key="account_student_id")
                account_password = st.text_input("Student Password", type="password", key="account_password")
                confirm_account_password = st.text_input("Confirm Password", type="password", key="confirm_account_password")
                create_account = st.form_submit_button("Create Account")

            if create_account:
                if account_student_id.strip() and account_password and confirm_account_password:
                    if account_password == confirm_account_password:
                        result = student_account(account_student_id.strip(), account_password)
                        if result:
                            st.success("Student account created successfully!")
                        else:
                            st.error("Student ID does not exist or account already exists!")
                    else:
                        st.error("Passwords do not match!")
                else:
                    st.warning("Please fill all fields!")

        students = get_all_students()
        columns = ["Student ID", "Name", "Email", "Branch", "Semester"]
        df = pd.DataFrame(students, columns=columns)

        st.metric("Total Registered Students", len(students))
        st.subheader("Registered Students")
        if students:
            st.dataframe(df, use_container_width=True, hide_index=True)
            csv = df.to_csv(index=False).encode("utf-8")
            st.download_button(
                label="📥 Download Student Records (CSV)",
                data=csv,
                file_name="student_records.csv",
                mime="text/csv"
            )
            generate_student_pdf(students)

            with open("student_records.pdf", "rb") as pdf_file:
                st.download_button(
                    label="📄 Download Student Records (PDF)",
                    data=pdf_file,
                    file_name="student_records.pdf",
                    mime="application/pdf"
                )
        else:
            st.info("No students registered yet.")

        st.divider()
        
        # ------------------- REGISTER NEW STUDENT -------------------------
        st.subheader("Register New Student")
        with st.form("student_form", clear_on_submit=True):
            new_student_id = st.text_input("Student ID")
            name = st.text_input("Full Name")
            email = st.text_input("Email")
            branch = st.selectbox("Branch", ["Data Science", "CSE", "IT", "ECE", "Mechanical"])
            semester = st.number_input("Semester", min_value=1, max_value=8, step=1)
            submit = st.form_submit_button("Add Student")

        if submit:
            if new_student_id.strip() and name.strip() and email.strip():
                try:
                    add_student(new_student_id.strip(), name.strip(), email.strip(), branch, semester)
                    st.success("Student registered successfully!")
                except sqlite3.IntegrityError as e:
                    if "students.email" in str(e):
                        st.error("This email address is already registered!")
                    elif "students.student_id" in str(e):
                        st.error("This student ID is already registered!")
                    else:
                        st.error("Database integrity error. Please check the entered details.")
                except Exception as e:
                    st.error(f"Something went wrong: {e}")
            else:
                st.warning("Please fill all required fields!")

        st.divider()
        
        # ----------------------- Search Student -------------------------------
        st.subheader("Search Student")
        search_query = st.text_input("Search by ID, Name or Email", key="student_search")
        if search_query:
            query = search_query.strip().lower()
            found_students = [
                student for student in students
                if query in str(student[0]).lower()
                or query in str(student[1]).lower()
                or query in str(student[2]).lower()
            ]
            if found_students:
                st.success(f"{len(found_students)} student(s) found!")
                st.dataframe(pd.DataFrame(found_students, columns=columns), use_container_width=True, hide_index=True)
            else:
                st.warning("No student found!")

        st.divider()
        
        # ---------------------------- Update Student --------------------------------
        st.subheader("Update Student")
        update_id = st.text_input("Enter Student ID to Update", key="update_student_id")
        if update_id:
            student_data = next((student for student in students if str(student[0]) == update_id.strip()), None)
            if student_data:
                with st.form("update_student_form"):
                    new_name = st.text_input("Name", value=student_data[1])
                    new_email = st.text_input("Email", value=student_data[2])
                    branches = ["Data Science", "CSE", "IT", "ECE", "Mechanical"]
                    current_branch = student_data[3] if student_data[3] in branches else branches[0]
                    new_branch = st.selectbox("Branch", branches, index=branches.index(current_branch))
                    new_semester = st.number_input("Semester", min_value=1, max_value=8, value=int(student_data[4]))
                    update_button = st.form_submit_button("Update Student")

                if update_button:
                    try:
                        update_student(update_id.strip(), new_name.strip(), new_email.strip(), new_branch, new_semester)
                        queue_message("success", "Student updated successfully!")
                        st.rerun()
                    except sqlite3.IntegrityError:
                        st.error("That email address is already registered.")
                    except Exception as e:
                        st.error(f"Error updating student: {e}")
            else:
                st.warning("Student ID not found!")

        st.divider()
        
        # ------------------------------ Delete Student --------------------------------------
        st.subheader("Delete Student")
        delete_id = st.text_input("Enter Student ID to Delete", key="delete_student_id")
        confirm_delete = st.checkbox("I confirm that I want to delete this student")
        if st.button("Delete Student", type="primary"):
            if delete_id.strip() and confirm_delete:
                try:
                    count = delete_student(delete_id.strip())
                    if count > 0:
                        st.success("Student deleted successfully!")
                    else:
                        st.success("Student ID not found!")

                    
                except Exception as e:
                    st.error(f"Unable to delete student: {e}")
            else:
                st.warning("Please enter Student ID and confirm deletion!")
    
    # ------------------------------ Attendance ---------------------------- 
    elif admin_page == "Attendance":
        st.header("Attendance Management")
        st.caption("Mark and view student attendance records.")
        selected_date = st.date_input("Select Attendance Date")
        attendance_date = selected_date.strftime("%d-%m-%Y")
        students = get_all_students()

        if students:
            st.subheader("Mark Student Attendance")
            st.caption("Choose Present or Absent for each student, then save the record.")
            for student in students:
                with st.container(border=True):
                    col1, col2, col3 = st.columns([1.2, 3, 1.5])
                    col1.markdown(f"**{student[0]}**")
                    col2.write(student[1])
                    status = col3.selectbox(
                        "Status", ["Present", "Absent"],
                        key=f"status_{student[0]}_{attendance_date}"
                    )
                    if st.button("Save Attendance", key=f"mark_{student[0]}_{attendance_date}"):
                        try:
                            result = mark_attendance(student[0], attendance_date, status)
                            if result:
                                st.success(f"Attendance saved for {student[1]}.")
                            else:
                                st.warning(f"Attendance already exists for {student[1]} on this date.")
                        except Exception as e:
                            st.error(f"Could not save attendance: {e}")
        else:
            st.info("No students registered yet.")

   # ------------------------ EDIT ATTENDANCE -------------------------

        st.divider()
        st.subheader("Edit Attendance")

        attendance_records = get_attendance()

        if attendance_records:
            attendance_options = {
                f"ID: {record[0]} | Student: {record[1]} | Date: {record[2]} | Status: {record[3]}": record
                for record in attendance_records
            }

            selected_attendance = st.selectbox(
                "Select Attendance Record",
                list(attendance_options.keys())
            )

            attendance_record = attendance_options[selected_attendance]

            new_status = st.selectbox(
                "Update Status",
                ["Present", "Absent"],
                index=["Present", "Absent"].index(attendance_record[3]),
                key="edit_attendance_status"
            )

            if st.button("Update Attendance", key="update_attendance_button"):
                result = update_attendance(
                    attendance_record[0], new_status
                )

                if result:
                    st.success("Attendance updated successfully!")
                    st.rerun()
                else:
                    st.error("Could not update attendance!")

        else:
            st.info("No attendance records available to edit.")   
            
        # -------------------------------- DELETE ATTENDANCE -------------------------

        st.divider()
        st.subheader("Delete Attendance")

        attendance_records = get_attendance()

        if attendance_records:
            delete_options = {
                f"ID: {record[0]} | Student: {record[1]} | Date: {record[2]} | Status: {record[3]}": record
                for record in attendance_records
            }

            selected_delete = st.selectbox(
                "Select Attendance Record to Delete",
                list(delete_options.keys()),
                key="delete_attendance_select"
            )

            delete_record = delete_options[selected_delete]

            confirm_delete = st.checkbox(
                "I confirm that I want to delete this attendance record.",
                key="confirm_attendance_delete"
            )

            if st.button("Delete Attendance", key="delete_attendance_button"):
                if confirm_delete:
                    result = delete_attendance(delete_record[0])

                    if result:
                        st.success("Attendance record deleted successfully!")
                        st.rerun()
                    else:
                        st.error("Could not delete attendance record!")
                else:
                    st.warning("Please confirm before deleting.")

        else:
            st.info("No attendance records available to delete.")     

        
        st.divider()
        st.subheader("Attendance Records")
        attendance_records = get_attendance()
        if attendance_records:
            attendance_df = pd.DataFrame(
                attendance_records,
                columns=["Attendance ID", "Student ID", "Attendance Date", "Status"]
            )

            st.subheader("Filter Attendance Records")

            col1, col2, col3 = st.columns(3)

            with col1:
                student_filter = st.text_input("Search by Student ID")

            with col2:
                date_filter = st.text_input("Filter by Date (DD-MM-YYYY)")

            with col3:
                status_filter = st.selectbox(
                    "Filter by Status",
                    ["All", "Present", "Absent"]
                )
            filtered_df = attendance_df.copy()

            if student_filter:
                filtered_df = filtered_df[
                    filtered_df["Student ID"].astype(str).str.contains(
                        student_filter, case=False
                    )
                ]

            if date_filter:
                filtered_df = filtered_df[
                    filtered_df["Attendance Date"].astype(str).str.contains(date_filter)
                ]

            if status_filter != "All":
                filtered_df = filtered_df[
                    filtered_df["Status"] == status_filter
                ]
            
            st.dataframe(filtered_df, use_container_width=True, hide_index=True)
            csv = filtered_df.to_csv(index=False).encode("utf-8")

            st.download_button(
                label="📥 Download Attendance Records (CSV)",
                data=csv,
                file_name="attendance_records.csv",
                mime="text/csv"
            )
            generate_attendance_pdf(attendance_records)

            with open("attendance_records.pdf", "rb") as pdf_file:
                st.download_button(
                    label="📄 Download Attendance Records (PDF)",
                    data=pdf_file,
                    file_name="attendance_records.pdf",
                    mime="application/pdf"
                )
        else:
            st.info("No attendance records found.")
            
    # ---------------------------- Marks ----------------------------------

    elif admin_page == "Marks & Results":
        st.header("Marks & Results Management")
        st.caption("Add student marks and view academic performance records.")
        st.subheader("Add Student Marks")

        with st.form("marks_form", clear_on_submit=True):
            marks_student_id = st.text_input("Student ID")
            subject = st.selectbox(
                "Select Subject",
                ["Mathematics", "Python", "DBMS", "Operating System", "Data Structures"]
            )
            semester = st.number_input("Semester", min_value=1, max_value=8, step=1)
            total_marks = st.number_input("Total Marks", min_value=1, value=100)
            marks_obtained = st.number_input(
                "Marks Obtained", min_value=0, max_value=int(total_marks), step=1
            )
            submit_marks = st.form_submit_button("Add Marks")

        if submit_marks:
            if marks_student_id.strip():
                try:
                    result = add_marks(
                        marks_student_id.strip(), subject, semester,
                        marks_obtained, total_marks
                    )
                    if result:
                        st.success("Marks added successfully!")
                    else:
                        st.error("Invalid Student ID or marks already exist!")
                except Exception as e:
                    st.error(f"Could not add marks: {e}")
            else:
                st.warning("Please enter Student ID!")
        
        # ------------------------- EDIT STUDENT MARKS ------------------------------

        st.divider()
        st.subheader("Edit Student Marks")

        marks_records = get_all_marks()

        if marks_records:
            marks_options = {
                f"ID: {record[0]} | Student: {record[1]} | {record[2]} | Semester: {record[3]}": record
                for record in marks_records
            }

            selected_marks = st.selectbox(
                "Select Marks Record to Edit",
                list(marks_options.keys())
            )

            record = marks_options[selected_marks]

            with st.form("edit_marks_form"):
                new_marks = st.number_input(
                    "Marks Obtained",
                    min_value=0,
                    max_value=int(record[5]),
                    value=int(record[4])
                )

                new_total = st.number_input(
                    "Total Marks",
                    min_value=1,
                    value=int(record[5])
                )

                update_button = st.form_submit_button("Update Marks")

            if update_button:
                if new_marks <= new_total:
                    result = update_marks(
                        record[0], new_marks, new_total
                    )

                    if result:
                        st.success("Marks updated successfully!")
                        st.rerun()
                    else:
                        st.error("Could not update marks!")
                else:
                    st.warning("Marks obtained cannot exceed total marks!")

        else:
            st.info("No marks records available to edit.")

        # ---------------------------- DELETE STUDENT MARKS ------------------------------

        st.divider()
        st.subheader("Delete Student Marks")
    
        marks_records = get_all_marks()

        if marks_records:
            delete_options = {
                f"ID: {record[0]} | Student: {record[1]} | {record[2]} | Semester: {record[3]}": record
                for record in marks_records
            }

            selected_delete = st.selectbox(
                "Select Marks Record to Delete",
                list(delete_options.keys()),
                key="delete_marks_select"
            )

            delete_record = delete_options[selected_delete]

            confirm_delete = st.checkbox(
                "I confirm that I want to delete this marks record.",
                key="confirm_marks_delete"
            )

            if st.button("Delete Marks", key="delete_marks_button"):
                if confirm_delete:
                    result = delete_marks(delete_record[0])

                    if result:
                        st.success("Marks record deleted successfully!")
                        st.rerun()
                    else:
                        st.error("Could not delete marks record!")
                else:
                    st.warning("Please confirm before deleting.")

        else:
            st.info("No marks records available to delete.")
        
        st.divider()
        st.subheader("All Marks Records")
        marks_records = get_all_marks()
        if marks_records:
            marks_df = pd.DataFrame(
                marks_records,
                columns=["Marks ID", "Student ID", "Subject", "Semester", "Marks Obtained", "Total Marks"]
            )
            st.subheader("Filter Marks Records")

            col1, col2, col3 = st.columns(3)

            with col1:
                student_filter = st.text_input("Search by Student ID")

            with col2:
                subject_filter = st.selectbox(
                    "Filter by Subject",
                    ["All", "Mathematics", "Python", "DBMS", "Operating System", "Data Structures"]
                )

            with col3:
                semester_filter = st.selectbox(
                    "Filter by Semester",
                    ["All", "1", "2", "3", "4", "5", "6", "7", "8"]
                )
            filtered_df = marks_df.copy()

            if student_filter:
                filtered_df = filtered_df[
                    filtered_df["Student ID"].astype(str).str.contains(
                        student_filter, case=False
                    )
                ]

            if subject_filter != "All":
                filtered_df = filtered_df[
                    filtered_df["Subject"] == subject_filter
                ]

            if semester_filter != "All":
                filtered_df = filtered_df[
                    filtered_df["Semester"] == int(semester_filter)
                ]
            st.dataframe(filtered_df, use_container_width=True, hide_index=True)
            csv = filtered_df.to_csv(index=False).encode("utf-8")

            st.download_button(
                label="📥 Download Marks Records (CSV)",
                data=csv,
                file_name="marks_records.csv",
                mime="text/csv"
            )
            generate_marks_pdf(marks_records)

            with open("marks_records.pdf", "rb") as pdf_file:
                st.download_button(
                    label="📄 Download Marks Records (PDF)",
                    data=pdf_file,
                    file_name="marks_records.pdf",
                    mime="application/pdf"
                )
        else:
            st.info("No marks records found.")

    # ----------------------------------Admin logout---------------------------------
    st.divider()
    if st.button("Logout", key="admin_logout"):
        for key in ("logged_in", "role", "student_id"):
            st.session_state.pop(key, None)
        st.session_state["logged_in"] = False
        st.rerun()

# ------------------------------ STUDENT DASHBOARD ---------------------------------

elif st.session_state["logged_in"] and st.session_state.get("role") == "student":
    student_id = st.session_state.get("student_id", "")
    student = get_student_by_id(student_id)

    st.title("Student Dashboard")
    if student:
        st.markdown(f"Welcome, **{student[1]}**!")
        st.caption("Here is your personal academic overview.")
        st.divider()
         
        #----------------PROFILE-----------------
        st.subheader("My Profile")
        with st.container(border=True):
            col1, col2 = st.columns(2)
            col1.write(f"**Student ID:** {student[0]}")
            col1.write(f"**Name:** {student[1]}")
            col1.write(f"**Email:** {student[2]}")
            col2.write(f"**Branch:** {student[3]}")
            col2.write(f"**Semester:** {student[4]}")
            
        st.divider()
        # --------------- EDIT PROFILE----------------------
        st.subheader("Edit Profile")
      
        with st.form("edit_profile_form"):
            updated_name = st.text_input(
                "Name",
                value=student[1]
            )

            updated_email = st.text_input(
                "Email",
                value=student[2]
            )

            update_profile = st.form_submit_button("Update Profile")

        if update_profile:
            if updated_name.strip() and updated_email.strip():
                result = update_student_profile(
                    student_id,
                    updated_name.strip(),
                    updated_email.strip()
                )

                if result:
                    st.success("Profile updated successfully!")
                    st.rerun()
                else:
                    st.error("Email is already registered or profile could not be updated!")
            else:
                st.warning("Name and email cannot be empty!")
    else:
        st.error("Student record not found!")
    
    # -----------------------ATTENDANCE------------------------
    st.divider()
    st.subheader("My Attendance")
    st.caption("Your attendance summary and recorded classes.")
    student_attendance = get_student_attendance(student_id)

    if student_attendance:
        total_classes = len(student_attendance)
        present_count = sum(1 for record in student_attendance if record[3] == "Present")
        attendance_percentage = (present_count / total_classes) * 100 if total_classes else 0

        col1, col2, col3 = st.columns(3)
        col1.metric("Total Classes", total_classes)
        col2.metric("Present", present_count)
        col3.metric("Attendance", f"{attendance_percentage:.2f}%")

        attendance_df = pd.DataFrame(
            student_attendance,
            columns=["Attendance ID", "Student ID", "Attendance Date", "Status"]
        )
        st.dataframe(attendance_df, use_container_width=True, hide_index=True)
    else:
        st.info("No attendance records found.")

    st.divider()
    # --------------- MARKS & RESULT -----------------------------
    st.subheader("My Results")
    st.caption("Your subject-wise marks and overall performance.")
    student_marks = get_student_marks(student_id)

    if student_marks:
        marks_df = pd.DataFrame(
            student_marks,
            columns=["Marks ID", "Student ID", "Subject", "Semester", "Marks Obtained", "Total Marks"]
        )
        st.dataframe(marks_df, use_container_width=True, hide_index=True)

        total_obtained = sum(record[4] for record in student_marks)
        total_maximum = sum(record[5] for record in student_marks)
        percentage = (total_obtained / total_maximum) * 100 if total_maximum else 0

        col1, col2, col3 = st.columns(3)
        col1.metric("Total Obtained", total_obtained)
        col2.metric("Maximum Marks", total_maximum)
        col3.metric("Overall Percentage", f"{percentage:.2f}%")
    else:
        st.info("No marks records found.")

    st.divider()
    # -------------------CHANGE PASSWORD--------------------------
    st.subheader("Change Password")

    with st.form("change_password_form"):
        current_password = st.text_input(
            "Current Password", type="password"
        )
        new_password = st.text_input(
            "New Password", type="password"
        )
        confirm_password = st.text_input(
            "Confirm New Password", type="password"
        )

        update_password = st.form_submit_button("Update Password")

    if update_password:
        if current_password and new_password and confirm_password:
            if new_password == confirm_password:
                if current_password == new_password:
                    st.warning("New password must be different from current password!")
                else:
                    result = change_student_password(
                        student_id, current_password, new_password
                    )

                    if result:
                        st.success("Password changed successfully!")
                    else:
                        st.error("Current password is incorrect!")
            else:
                st.error("New passwords do not match!")
        else:
            st.warning("Please fill all password fields!")

    st.divider()
    if st.button("Logout", key="student_logout"):
        for key in ("logged_in", "role", "student_id"):
            st.session_state.pop(key, None)
        st.session_state["logged_in"] = False
        st.rerun()

# ---------------- FOOTER ----------------

if st.session_state.get("logged_in"):
    st.markdown(
        '<div class="footer-note">Student Management System · Academic records made simple</div>',
        unsafe_allow_html=True
    )
