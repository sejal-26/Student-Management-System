

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER


def generate_student_pdf(students, file_path="student_records.pdf"):

    pdf = SimpleDocTemplate(
        file_path,
        pagesize=landscape(A4)
    )

    styles = getSampleStyleSheet()
    title_style = styles["Title"]
    title_style.alignment = TA_CENTER

    elements = []

    # PDF Title
    elements.append(Paragraph("Student Records Report", title_style))
    elements.append(Spacer(1, 20))

    # Table Data
    data = [
        ["Student ID", "Name", "Email", "Branch", "Semester"]
    ]

    for student in students:
        data.append([
            student[0],
            student[1],
            student[2],
            student[3],
            student[4]
        ])

    # Create Table
    table = Table(data, repeatRows=1)

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#294638")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         [colors.white, colors.HexColor("#E7E5DC")])
    ]))

    elements.append(table)

    # Generate PDF
    pdf.build(elements)





def generate_attendance_pdf(attendance_records, file_path="attendance_records.pdf"):

    pdf = SimpleDocTemplate(
        file_path,
        pagesize=landscape(A4)
    )

    styles = getSampleStyleSheet()
    title_style = styles["Title"]
    title_style.alignment = TA_CENTER

    elements = []

    # PDF Title
    elements.append(Paragraph("Attendance Report", title_style))
    elements.append(Spacer(1, 20))

    # Table Data
    data = [
        ["Attendance ID", "Student ID", "Attendance Date", "Status"]
    ]

    for record in attendance_records:
        data.append([
            record[0],
            record[1],
            record[2],
            record[3]
        ])

    # Create Table
    table = Table(data, repeatRows=1)

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#294638")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         [colors.white, colors.HexColor("#E7E5DC")])
    ]))

    elements.append(table)

    # Generate PDF
    pdf.build(elements)





def generate_marks_pdf(marks_records, file_path="marks_records.pdf"):

    pdf = SimpleDocTemplate(
        file_path,
        pagesize=landscape(A4)
    )

    styles = getSampleStyleSheet()
    title_style = styles["Title"]
    title_style.alignment = TA_CENTER

    elements = []

    # PDF Title
    elements.append(Paragraph("Student Marks & Results Report", title_style))
    elements.append(Spacer(1, 20))

    # Table Data
    data = [
        ["Marks ID", "Student ID", "Subject", "Semester",
         "Marks Obtained", "Total Marks", "Percentage"]
    ]

    for record in marks_records:
        percentage = (record[4] / record[5]) * 100 if record[5] else 0

        data.append([
            record[0],
            record[1],
            record[2],
            record[3],
            record[4],
            record[5],
            f"{percentage:.2f}%"
        ])

    # Create Table
    table = Table(data, repeatRows=1)

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#294638")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         [colors.white, colors.HexColor("#E7E5DC")])
    ]))

    elements.append(table)

    # Generate PDF
    pdf.build(elements)
