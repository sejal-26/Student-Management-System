

# 🎓 Student Management System

A web-based Student Management System built using **Python, Streamlit, and SQLite**. It provides an easy-to-use interface for managing student records, attendance, academic results, and student accounts.

## 🌐 Live Demo

The application is deployed using Streamlit Community Cloud.

**Live Website:** [Student Management System](https://student-management-system-73vkxndpdv8pybinwtktmi.streamlit.app)



## ✨ Features

### 🔐 Authentication
- Admin registration and login
- Student account creation and login
- Secure password hashing
- Forgot password and password reset
- Student password change

### 👨‍🎓 Student Management
- Add new students
- View registered students
- Search student records
- Update student details
- Delete student records
- Student profile management

### 📅 Attendance Management
- Mark student attendance
- View attendance records
- Edit and delete attendance
- Calculate attendance percentage
- Student-wise attendance reports

### 📊 Marks & Results
- Add student marks
- Update and delete marks
- View academic results
- Calculate percentage
- Subject-wise performance records

### 📈 Admin Dashboard
- Total student statistics
- Branch-wise student distribution
- Semester-wise student distribution
- Attendance analytics
- Academic performance analytics

### 📄 Reports & Downloads
- Download student records in CSV and PDF
- Download attendance records in CSV and PDF
- Download marks records in CSV and PDF

### 🎨 User Interface
- Interactive Streamlit dashboard
- Custom CSS styling
- Separate Admin and Student dashboards

## 🛠️ Technologies Used

- Python
- Streamlit
- SQLite
- Pandas
- ReportLab
- HTML and CSS

## 📁 Project Structure

```text
Student Management/
│
├── app.py
├── database.py
├── pdf_reports.py
├── seed_data.py
├── student.db
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/sejal-26/Student-Management-System.git
```

### 2. Navigate to the project folder

```bash
cd Student-Management-System
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## 🔒 Database

The project uses SQLite to store student information, user accounts, attendance records, and academic marks.

## 🎯 Project Objective

The main objective of this project is to simplify student record management through a centralized application while providing practical experience with Python programming, database management, authentication, and web application development.

## 👩‍💻 Author

**Sejal Malviya**

Student Management System — Python Project

## 🌐 Live Demo

Try the application here:

[Student Management System](https://student-management-system-73vkxndpdv8pybinwtktmi.streamlit.app)
