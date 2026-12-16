# Student Management System

A Python-based Student Management System with a colourful Streamlit dashboard and SQLite database. This application allows users to manage student records through simple and user-friendly operations.

## Features

- **Add Student:** Add new student details.
- **View Students:** Display all registered students.
- **Search Student:** Search students using their ID or name.
- **Update Student:** Modify existing student information.
- **Delete Student:** Remove student records with confirmation.
- **Dashboard:** View student statistics and department information.
- **Analytics:** Visualize student data using charts.

## Technologies Used

- Python
- SQLite
- Streamlit
- Pandas
- Plotly
- VS Code
- Git and GitHub

## Project Structure

```text
student-management-system/
│
├── app.py
├── main.py
├── README.md
│
├── database/
│   └── students.db
│
└── (other project files)
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd student-management-system
```

### 3. Install Required Libraries

```bash
py -m pip install streamlit pandas plotly
```

### 4. Run the Application

```bash
py -m streamlit run app.py
```

The application will open in your web browser.

## Database

The project uses SQLite to store student information, including:

- Student ID
- Name
- Age
- Department
- Email

Existing student records are stored in the `database/students.db` file.

## Project Objective

The objective of this project is to develop a simple and user-friendly application for managing student information while demonstrating Python programming, database connectivity, CRUD operations and dashboard development.

## Future Enhancements

- User login and authentication
- Export student records to Excel or PDF
- Student attendance management
- Improved reporting features

## Author

Developed as a Computer Science Engineering academic project.

