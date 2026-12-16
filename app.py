
import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px
from pathlib import Path

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Student Management System",
    page_icon="🎓",
    layout="wide"
)

# ---------------- DATABASE ----------------

DB_PATH = Path(__file__).parent / "database" / "students.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def get_students():
    conn = get_connection()
    data = pd.read_sql_query(
        "SELECT * FROM students ORDER BY id",
        conn
    )
    conn.close()
    return data


# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background: linear-gradient(135deg, #F3F0FF, #EAF3FF);
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #24105C, #7138C8);
}

[data-testid="stSidebar"] * {
    color: white !important;
    font-size: 22px !important;
}

/* Dashboard headings */
.main-title {
    font-size: 46px !important;
    font-weight: 900;
    color: #5425A5;
}

.subtitle {
    font-size: 24px !important;
    color: #66558A;
}

h1 {
    font-size: 43px !important;
    color: #5425A5 !important;
}

h2 {
    font-size: 36px !important;
    color: #5425A5 !important;
}

h3 {
    font-size: 30px !important;
    color: #5425A5 !important;
}

/* Normal text */
p, label {
    font-size: 23px !important;
}

/* Input boxes */
.stTextInput input,
.stNumberInput input {
    font-size: 25px !important;
    min-height: 58px !important;
    background-color: #F0EAFF !important;
    border: 2px solid #B99AEF !important;
    border-radius: 12px !important;
}

/* Input labels */
[data-testid="stWidgetLabel"] p {
    font-size: 23px !important;
    font-weight: 700 !important;
}

/* Select boxes */
.stSelectbox div[data-baseweb="select"] {
    font-size: 24px !important;
    background-color: #E8F1FF !important;
    border-radius: 12px !important;
}

/* Forms */
[data-testid="stForm"] {
    background: linear-gradient(135deg, #EDE5FF, #DCEEFF);
    padding: 32px;
    border-radius: 20px;
    border: 2px solid #C5A8FF;
    box-shadow: 0 5px 18px rgba(70, 40, 130, 0.10);
}

/* Buttons */
.stButton button,
.stFormSubmitButton button {
    font-size: 24px !important;
    font-weight: bold !important;
    min-height: 60px !important;
    background: linear-gradient(90deg, #7138C8, #3976E8) !important;
    color: white !important;
    border-radius: 13px !important;
    border: none !important;
}

/* Metric cards */
[data-testid="stMetric"] {
    background: linear-gradient(135deg, #E9DDFF, #DCEBFF);
    padding: 28px;
    border-radius: 18px;
    border: 2px solid #C5A8FF;
    box-shadow: 0 4px 15px rgba(0,0,0,0.06);
}

[data-testid="stMetricLabel"] {
    font-size: 22px !important;
    font-weight: bold !important;
}

[data-testid="stMetricValue"] {
    font-size: 44px !important;
    color: #5425A5 !important;
    font-weight: 900 !important;
}

/* Student table */
.student-table {
    width: 100%;
    border-collapse: collapse;
    background: white;
    border-radius: 12px;
    overflow: hidden;
}

.student-table th {
    background: #7138C8 !important;
    color: white !important;
    font-size: 25px !important;
    font-weight: bold !important;
    padding: 22px !important;
    text-align: left !important;
}

.student-table td {
    color: #30204D !important;
    font-size: 23px !important;
    padding: 20px !important;
    border: 1px solid #D9CCF5;
}

.student-table tr:nth-child(even) {
    background: #EDE7FF !important;
}

.student-table tr:nth-child(odd) {
    background: #E7F3FF !important;
}

/* Checkbox */
[data-testid="stCheckbox"] label {
    font-size: 22px !important;
}

/* Radio buttons */
[data-testid="stRadio"] label {
    font-size: 22px !important;
}

/* Alert messages */
[data-testid="stAlert"] {
    font-size: 22px !important;
    border-radius: 14px;
}

/* Captions */
[data-testid="stCaptionContainer"] {
    font-size: 19px !important;
}

</style>
""", unsafe_allow_html=True)


# ---------------- DISPLAY TABLE ----------------

def display_students(data):

    if data.empty:
        st.info("No student records found.")
        return

    table_html = data.to_html(
        index=False,
        escape=True,
        classes="student-table"
    )

    st.markdown(
        table_html,
        unsafe_allow_html=True
    )


# ---------------- SIDEBAR ----------------

st.sidebar.title("🎓 STUDENT HUB")
st.sidebar.markdown("---")
st.sidebar.caption("MANAGEMENT MENU")

menu = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home Dashboard",
        "➕ Add Student",
        "👥 View Students",
        "🔍 Search Student",
        "✏️ Update Student",
        "🗑️ Delete Student",
        "📊 Analytics"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("Student Management System")
st.sidebar.caption("Version 1.0")


# Load latest student records

df = get_students()


# ---------------- HOME DASHBOARD ----------------

if menu == "🏠 Home Dashboard":

    st.markdown(
        '<div class="main-title">🎓 Student Management Dashboard</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Welcome! Here is your student database overview.</div>',
        unsafe_allow_html=True
    )

    st.write("")

    total_students = len(df)

    total_departments = (
        df["department"].nunique()
        if total_students else 0
    )

    average_age = (
        round(df["age"].mean(), 1)
        if total_students else 0
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("👨‍🎓 Total Students", total_students)
    col2.metric("🏢 Departments", total_departments)
    col3.metric("🎂 Average Age", average_age)
    col4.metric("💾 Database Records", total_students)

    st.markdown("---")

    if not df.empty:

        dept_counts = (
            df["department"]
            .value_counts()
            .rename_axis("Department")
            .reset_index(name="Students")
        )

        left, right = st.columns(2)

        with left:

            st.subheader("📊 Department-wise Students")

            fig = px.bar(
                dept_counts,
                x="Department",
                y="Students",
                color="Department",
                text="Students",
                color_discrete_sequence=px.colors.qualitative.Bold
            )

            fig.update_layout(
                plot_bgcolor="white",
                paper_bgcolor="white",
                font=dict(size=20),
                showlegend=False
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with right:

            st.subheader("🍩 Student Distribution")

            fig = px.pie(
                dept_counts,
                names="Department",
                values="Students",
                hole=0.45,
                color_discrete_sequence=px.colors.qualitative.Pastel
            )

            fig.update_layout(
                paper_bgcolor="white",
                font=dict(size=20)
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    st.markdown("---")

    st.subheader("👥 All Student Records")

    st.caption(f"Showing all {total_students} students")

    display_students(df)


# ---------------- ADD STUDENT ----------------

elif menu == "➕ Add Student":

    st.title("➕ Register New Student")

    st.write("Enter the student details below.")

    with st.form("add_student_form"):

        name = st.text_input("Student Name")

        col1, col2 = st.columns(2)

        with col1:
            age = st.number_input(
                "Age",
                min_value=1,
                max_value=100,
                value=18
            )

        with col2:
            department = st.selectbox(
                "Department",
                ["CSE", "IT", "ECE", "EEE", "MECH"]
            )

        email = st.text_input("Email Address")

        submit = st.form_submit_button(
            "➕ Add Student",
            use_container_width=True
        )

        if submit:

            if not name.strip() or not email.strip():
                st.error("Please fill in all fields.")

            elif "@" not in email or "." not in email:
                st.error("Enter a valid email address.")

            else:

                conn = get_connection()

                try:

                    conn.execute(
                        """
                        INSERT INTO students
                        (name, age, department, email)
                        VALUES (?, ?, ?, ?)
                        """,
                        (
                            name.strip(),
                            int(age),
                            department,
                            email.strip()
                        )
                    )

                    conn.commit()

                    st.success(
                        "Student added successfully! 🎉"
                    )

                    st.balloons()
                    st.rerun()

                except sqlite3.IntegrityError:
                    st.error(
                        "This student record could not be added."
                    )

                except sqlite3.Error as e:
                    st.error(f"Database error: {e}")

                finally:
                    conn.close()


# ---------------- VIEW STUDENTS ----------------

elif menu == "👥 View Students":

    st.title("👥 All Student Records")

    st.metric("Total Students", len(df))

    search = st.text_input("🔍 Search by student name")

    if search.strip():

        filtered = df[
            df["name"].str.contains(
                search.strip(),
                case=False,
                na=False
            )
        ]

    else:
        filtered = df

    st.write(f"Showing {len(filtered)} records")

    display_students(filtered)


# ---------------- SEARCH STUDENT ----------------

elif menu == "🔍 Search Student":

    st.title("🔍 Search Student")

    search_type = st.radio(
        "Search using",
        ["Student ID", "Student Name"],
        horizontal=True
    )

    if search_type == "Student ID":

        student_id = st.number_input(
            "Enter Student ID",
            min_value=1,
            step=1
        )

        if st.button("🔍 Search Student"):

            result = df[df["id"] == student_id]

            if not result.empty:

                st.success("Student found!")

                display_students(result)

            else:
                st.error("Student not found.")

    else:

        student_name = st.text_input(
            "Enter Student Name"
        )

        if st.button("🔍 Search Student"):

            if not student_name.strip():
                st.warning("Enter a student name.")

            else:

                result = df[
                    df["name"].str.contains(
                        student_name.strip(),
                        case=False,
                        na=False
                    )
                ]

                if not result.empty:

                    st.success("Matching students found!")

                    display_students(result)

                else:
                    st.error("Student not found.")


# ---------------- UPDATE STUDENT ----------------

elif menu == "✏️ Update Student":

    st.title("✏️ Update Student Details")

    if df.empty:

        st.info("No students available to update.")

    else:

        student_id = st.selectbox(
            "Select Student ID",
            df["id"].tolist()
        )

        student = df[df["id"] == student_id].iloc[0]

        st.subheader("📋 Current Student Details")

        display_students(pd.DataFrame([student]))

        departments = [
            "CSE", "IT", "ECE", "EEE", "MECH"
        ]

        current_department = student["department"]

        if current_department not in departments:
            departments.append(current_department)

        with st.form("update_student_form"):

            name = st.text_input(
                "Student Name",
                value=str(student["name"])
            )

            col1, col2 = st.columns(2)

            with col1:

                age = st.number_input(
                    "Age",
                    min_value=1,
                    max_value=100,
                    value=int(student["age"])
                )

            with col2:

                department = st.selectbox(
                    "Department",
                    departments,
                    index=departments.index(current_department)
                )

            email = st.text_input(
                "Email Address",
                value=str(student["email"])
            )

            update = st.form_submit_button(
                "💾 Update Student",
                use_container_width=True
            )

            if update:

                if not name.strip() or not email.strip():

                    st.error("Please fill in all fields.")

                elif "@" not in email or "." not in email:

                    st.error("Enter a valid email address.")

                else:

                    conn = get_connection()

                    try:

                        conn.execute(
                            """
                            UPDATE students
                            SET name = ?,
                                age = ?,
                                department = ?,
                                email = ?
                            WHERE id = ?
                            """,
                            (
                                name.strip(),
                                int(age),
                                department,
                                email.strip(),
                                int(student_id)
                            )
                        )

                        conn.commit()

                        st.success(
                            "Student details updated successfully! 🎉"
                        )

                        st.rerun()

                    except sqlite3.Error as e:
                        st.error(f"Database error: {e}")

                    finally:
                        conn.close()


# ---------------- DELETE STUDENT ----------------

elif menu == "🗑️ Delete Student":

    st.title("🗑️ Delete Student")

    if df.empty:

        st.info("No students available to delete.")

    else:

        student_id = st.selectbox(
            "Select Student ID to Delete",
            df["id"].tolist()
        )

        student = df[df["id"] == student_id].iloc[0]

        st.subheader("📋 Student Details")

        display_students(pd.DataFrame([student]))

        st.warning(
            "Please verify the student details before deleting."
        )

        confirm = st.checkbox(
            "I confirm that I want to delete this student."
        )

        if st.button(
            "🗑️ Delete Student",
            disabled=not confirm,
            use_container_width=True
        ):

            conn = get_connection()

            try:

                conn.execute(
                    "DELETE FROM students WHERE id = ?",
                    (int(student_id),)
                )

                conn.commit()

                st.success("Student deleted successfully! 🎉")

                st.rerun()

            except sqlite3.Error as e:
                st.error(f"Database error: {e}")

            finally:
                conn.close()


# ---------------- ANALYTICS ----------------

elif menu == "📊 Analytics":

    st.title("📊 Student Analytics")

    if df.empty:

        st.info("No student data available.")

    else:

        dept_counts = (
            df["department"]
            .value_counts()
            .rename_axis("Department")
            .reset_index(name="Students")
        )

        st.subheader("Department Statistics")

        display_students(dept_counts)

        fig = px.bar(
            dept_counts,
            x="Department",
            y="Students",
            color="Department",
            text="Students",
            color_discrete_sequence=px.colors.qualitative.Bold
        )

        fig.update_layout(
            font=dict(size=22),
            paper_bgcolor="white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )
