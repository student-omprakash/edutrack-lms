# 🎓 Smart Learning Management System (LMS)

A comprehensive, production-ready **Smart Learning Management & Campus ERP System** built with **Python**, **Django**, **Bootstrap 5**, and **SQLite / MySQL**.

Designed for universities, colleges, and academies — seamlessly integrating curriculum delivery, assignments, automated timed examinations, academic program schedules, student attendance, hostel accommodations, and online student fee payment receipts into one unified portal.

---

## 🚀 Key Modules & Features

### 1. Dual-Role Authentication & Access Control
- **Student & Instructor Sign Up**: Dedicated registration with role selection.
- **Custom User Model**: Extended Django `AbstractUser` with profile pictures, bio, and role tags (`is_teacher()`, `is_student()`).
- **Dynamic Role Dashboards**: Separate high-level metrics for teachers (enrollment counts, pending grading, fee collection) vs. students (course progress, attendance %, hostel status, outstanding fee vouchers).

### 2. Courses & Curriculum Management
- **Course Publishing**: Instructors create and manage courses with titles, descriptions, and cover media.
- **Ordered Syllabus**: Modular lessons with text content and embedded lecture videos.
- **One-Click Enrollment**: Students can browse all courses, search by keyword, and enroll in one click.
- **Progress Tracking**: Real-time animated progress bars and completion percentages per course.

### 3. Assignment Submission & Evaluation
- **Assignment Creation**: Set titles, instructions, deadlines, and max marks.
- **Student Submissions**: Submit text solutions and/or file attachments before the deadline.
- **Overdue Detection**: Automatic overdue badges and status indicators.
- **Instructor Grading**: Enter marks and qualitative feedback directly into student submissions.

### 4. Interactive Timed Quizzes & Auto-Evaluation
- **Quiz Engine**: Configure time limits (in minutes) and passing score thresholds (%).
- **Question Types**: Support for Single Choice and Multiple Choice questions.
- **Live Countdown Timer**: JavaScript-based countdown timer with auto-submit warning.
- **Instant Auto-Grading**: Real-time score calculation, percentage, and Pass/Fail status.
- **Detailed Review**: Students can review each question with visual indicators for correct and selected answers.
- **Instructor Results View**: Teachers can inspect all student attempts and average scores.

### 5. 🏛️ Academics & Attendance Management
- **Departments & Programs**: Multi-department support (Computer Science, Artificial Intelligence, etc.) and degree programs (B.Tech, M.Tech, etc.).
- **Weekly Class Timetable**: Filterable day-by-day lecture schedule displaying time windows, lecture halls, and faculty.
- **Attendance System**:
  - **Instructor Roll Call**: Daily attendance marker for enrolled students (Present, Late, Absent).
  - **Student Attendance Tracker**: Cumulative attendance percentage with visual indicators for the mandatory 75% attendance threshold.

### 6. 🛏️ Hostel Room Allocation & Housing
- **Hostel Buildings**: Manage Boys' and Girls' residence halls, wardens, and contacts.
- **Room Inventory**: Single AC, Double Sharing, and Triple Sharing rooms with occupancy trackers.
- **Student Applications**: Apply online for preferred hostel rooms.
- **Warden Management**: Approve/reject room requests and track room vacancies.
- **Resident Hub**: View assigned room number, floor level, amenities, warden contact, and roommates.

### 7. 💳 Student Fees, Invoicing & Receipts
- **Fee Categories**: Tuition Fees, Hostel & Mess Charges, Examination Fees, and Library Deposits.
- **Student Billing**: Automated generation of digital fee invoices with unique invoice numbers.
- **Instant Quick-Pay Modal**: Real-time simulated payment modal supporting Credit/Debit Card, UPI / QR Code scan, and Net Banking with immediate DOM state updates (unpaid to paid badge, remaining due counter decrement, receipt generation).
- **Official Printable Receipts**: Instant generation of certified electronic payment receipts with transaction IDs, itemized breakdowns, and registrar seal.

### 8. 📢 Campus Announcements & Live Notice Board
- **Real-Time Notice System**: Categorized announcements (Academic, Examinations, Hostel, Fees, General Notices) with urgency levels (Normal, High, Urgent Alert).
- **Navbar Notification Bell**: Real-time unread alert badge with instant dropdown preview across all pages.
- **Interactive Board**: Instant category filtering, real-time keyword search, and instructor broadcast modal.


---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| **Python 3.10+** | Backend Programming Language |
| **Django 4.2+** | High-level Python Web Framework (MVT Architecture) |
| **HTML5 & CSS3** | Clean semantic structure and responsive layouts |
| **Bootstrap 5** | Modern UI styling, components, cards, modals, and grids |
| **JavaScript (ES6)** | Dynamic countdown quiz timer, interactive options & tabs |
| **Font Awesome 6** | Modern UI icons |
| **SQLite / MySQL** | Relational Database (SQLite for dev, MySQL-ready for prod) |
| **Pillow** | Image processing for course thumbnails and profile avatars |
| **Crispy Forms + Bootstrap 5** | Polished form rendering and validation |
| **Git & GitHub** | Version control |
| **Render / AWS** | Production cloud hosting and deployment |

---

## 📁 Project Architecture

```
LMS(Django)/
├── accounts/           # User authentication, role-based profiles & forms
├── courses/            # Course creation, lessons, curriculum & enrollments
├── assignments/        # Assignment submission & teacher grading system
├── quizzes/            # Timed quiz engine, questions, choices & auto-grading
├── academics/          # Departments, degree programs, timetables & attendance
├── hostels/            # Residence halls, room allocations & warden management
├── fees/               # Student billing, payment simulation & official receipts
├── dashboard/          # Central role-based landing & campus analytics
├── lms_project/        # Root settings, URLs, WSGI/ASGI
├── templates/          # Bootstrap 5 responsive templates
│   ├── base.html       # Universal responsive navbar & footer
│   ├── home.html       # Hero landing page & features showcase
│   ├── accounts/       # Register, login, profile
│   ├── courses/        # Course catalog, detail, lesson viewer
│   ├── assignments/    # Submissions and grading interface
│   ├── quizzes/        # Interactive timer quiz & score review
│   ├── academics/      # Department overview, weekly timetable & attendance
│   ├── hostels/        # Hostels list, application form, my room & roommates
│   ├── fees/           # Finance dashboard, payment portal & printable receipt
│   └── dashboard/      # Role-specific analytics dashboard
├── static/css/         # Custom gradient styles, cards, and animations
├── media/              # User uploads (thumbnails, profiles, submissions)
├── manage.py
├── seed_db.py          # Automated database seeding script
├── requirements.txt
└── README.md
```

---

## ⚡ Quick Start & Local Setup

### 1. Clone & Navigate to Project
```bash
git clone <your-repo-url>
cd "LMS(Django)"
```

### 2. Create and Activate Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate    # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Seed Demo Data (Courses, Timetable, Hostels, Fees & Users)
```bash
python seed_db.py
```

### 6. Start the Development Server
```bash
python manage.py runserver
```

Open your browser and navigate to: **[http://127.0.0.1:8000/](http://127.0.0.1:8000/)**

---

## 🔑 Pre-Configured Demo Credentials

The database seeding script (`seed_db.py`) sets up ready-to-test accounts:

| Role | Username | Password | Email | Access |
|---|---|---|---|---|
| **Super Admin** | `admin` | `admin123` | `admin@smartlms.io` | Full System Access & Django Admin |
| **Instructor** | `teacher_sarah` | `teacher123` | `sarah.johnson@smartlms.io` | Course & Quiz Creation, Attendance & Hostel Management |
| **Student** | `student_alex` | `student123` | `alex.rivera@smartlms.io` | Enrolled Courses, Attendance Tracker, Hostel Room & Fees Portal |

---

## 🧪 Running Automated Tests

Run the built-in test suite to verify application integrity across all modules:
```bash
python manage.py test
```

---

## 🌐 Deployment Guide (Render / AWS)

### Deploying to Render
1. Push your repository to **GitHub**.
2. Log into [Render.com](https://render.com) and create a **New Web Service**.
3. Connect your repository.
4. Set the following build settings:
   - **Environment**: `Python 3`
   - **Build Command**:
     ```bash
     pip install -r requirements.txt && python manage.py migrate && python seed_db.py
     ```
   - **Start Command**:
     ```bash
     gunicorn lms_project.wsgi:application
     ```
5. Add Environment Variables:
   - `DEBUG`: `False`
   - `SECRET_KEY`: `<your-random-secret-key>`
   - `ALLOWED_HOSTS`: `.onrender.com`

---

## 📄 License
This project is open-source and available under the **MIT License**.
