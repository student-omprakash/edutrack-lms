import os
import django
from django.utils import timezone
from datetime import timedelta, date, time

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'lms_project.settings')
django.setup()

from accounts.models import User
from courses.models import Course, Enrollment, Lesson, LessonProgress
from assignments.models import Assignment, Submission
from quizzes.models import Quiz, Question, Choice, QuizAttempt, QuizAnswer, LiveQuizSession
from academics.models import Department, Program, Semester, StudentAcademicProfile, Timetable, Attendance
from hostels.models import Hostel, Room, HostelAllocation
from fees.models import FeeCategory, FeeInvoice, Payment

def seed_data():
    print("🌱 Seeding Smart LMS Complete Campus Data...")

    # 1. Superuser
    admin, _ = User.objects.get_or_create(
        username='admin',
        defaults={
            'email': 'admin@smartlms.io',
            'first_name': 'System',
            'last_name': 'Administrator',
            'role': User.TEACHER,
            'bio': 'LMS Platform Super Administrator & Dean of Technology.'
        }
    )
    if _:
        admin.set_password('admin123')
        admin.is_staff = True
        admin.is_superuser = True
        admin.save()
        print("  ✅ Admin created: admin / admin123")

    # 2. Teacher
    teacher, t_created = User.objects.get_or_create(
        username='teacher_sarah',
        defaults={
            'email': 'sarah.johnson@smartlms.io',
            'first_name': 'Sarah',
            'last_name': 'Johnson',
            'role': User.TEACHER,
            'bio': 'Senior Software Architect & HOD Computer Science with 10+ years of teaching experience.'
        }
    )
    if t_created:
        teacher.set_password('teacher123')
        teacher.save()
        print("  ✅ Teacher created: teacher_sarah / teacher123")

    # 3. Student
    student, s_created = User.objects.get_or_create(
        username='student_alex',
        defaults={
            'email': 'alex.rivera@smartlms.io',
            'first_name': 'Alex',
            'last_name': 'Rivera',
            'role': User.STUDENT,
            'bio': 'Undergraduate Computer Science student passionate about full-stack engineering and distributed systems.'
        }
    )
    if s_created:
        student.set_password('student123')
        student.save()
        print("  ✅ Student created: student_alex / student123")

    # 4. Courses
    c1, _ = Course.objects.get_or_create(
        title="Full Stack Web Development with Django & Python",
        defaults={
            'teacher': teacher,
            'description': "Master modern web development from the ground up! Learn Python, Django 4+, REST APIs, Bootstrap 5, database design, and real-world deployment on cloud platforms.",
            'is_active': True
        }
    )

    c2, _ = Course.objects.get_or_create(
        title="Data Science & Machine Learning Fundamentals",
        defaults={
            'teacher': teacher,
            'description': "Dive into data analysis with Pandas, NumPy, visualization with Matplotlib, and build predictive machine learning models with Scikit-Learn.",
            'is_active': True
        }
    )

    c3, _ = Course.objects.get_or_create(
        title="DevOps, Docker & Cloud Deployment (AWS & Render)",
        defaults={
            'teacher': admin,
            'description': "Learn how to containerize Django applications with Docker, configure CI/CD pipelines with GitHub Actions, and deploy to AWS and Render with SSL.",
            'is_active': True
        }
    )
    print("  ✅ Courses created: 3 courses")

    # 5. Lessons for Course 1
    lessons_data = [
        ("Module 1: Introduction to Python & Django Framework", "Welcome to modern web development! In this lesson, we cover Django's MVT architectural pattern, request lifecycle, project structure, and settings configuration.", "https://www.youtube.com/watch?v=rHux0gMZ3Eg", 1),
        ("Module 2: Django Models, Migrations & ORM", "Explore how Django ORM maps Python classes to relational database tables. Learn querying methods, ForeignKey relations, and database migration management.", "https://www.youtube.com/watch?v=F5mRW0jo-U4", 2),
        ("Module 3: Dynamic Views, URL Routing & Templates", "Master function-based and class-based views, URL naming patterns, context dictionaries, template inheritance with Bootstrap 5, and custom template tags.", "https://www.youtube.com/watch?v=sm1mokevMWk", 3),
        ("Module 4: Authentication, Permissions & Middleware", "Implement user registration, secure password hashing, session authentication, decorators, and custom role-based permissions.", "https://www.youtube.com/watch?v=8zVpL16Y17s", 4),
    ]

    for title, content, vid, order in lessons_data:
        Lesson.objects.get_or_create(
            course=c1,
            title=title,
            defaults={'content': content, 'video_url': vid, 'order': order}
        )
    print("  ✅ Lessons configured")

    # Enrollment
    Enrollment.objects.get_or_create(student=student, course=c1)
    Enrollment.objects.get_or_create(student=student, course=c2)

    # Lesson Progress
    l1 = Lesson.objects.filter(course=c1, order=1).first()
    l2 = Lesson.objects.filter(course=c1, order=2).first()
    if l1:
        LessonProgress.objects.get_or_create(student=student, lesson=l1, defaults={'completed': True, 'completed_at': timezone.now() - timedelta(days=2)})
    if l2:
        LessonProgress.objects.get_or_create(student=student, lesson=l2, defaults={'completed': True, 'completed_at': timezone.now() - timedelta(days=1)})

    # Assignment
    asg1, _ = Assignment.objects.get_or_create(
        course=c1,
        title="Assignment 1: Build a Django Student Registration & Auth Flow",
        defaults={
            'description': "Create a complete Django application implementing custom User registration with role selection (Student/Teacher). Ensure proper password validation, login redirect, and flash alerts using Bootstrap 5.",
            'due_date': timezone.now() + timedelta(days=7),
            'max_marks': 100
        }
    )

    Submission.objects.get_or_create(
        assignment=asg1,
        student=student,
        defaults={
            'text_answer': "Completed custom User model extending AbstractUser with 'role' choices. Registered views for custom login, logout, and registration with Crispy Bootstrap 5 forms.",
            'grade': 94.0,
            'feedback': "Outstanding implementation! Clean code structure and good security practices."
        }
    )

    # Quiz
    quiz1, _ = Quiz.objects.get_or_create(
        course=c1,
        title="Django & Python Comprehensive Assessment",
        defaults={
            'description': "Test your understanding of core Django concepts, ORM relations, middleware, authentication, and HTTP request lifecycles. 15 minutes time limit.",
            'time_limit': 15,
            'pass_mark': 60
        }
    )

    # Questions
    q_data = [
        ("Which architectural pattern does Django strictly follow?", "MVT (Model-View-Template)", ["MVT (Model-View-Template)", "MVVM", "VIPER", "Flux"]),
        ("What command creates new database migrations based on model changes in Django?", "python manage.py makemigrations", ["python manage.py makemigrations", "python manage.py migrate", "python manage.py syncdb", "python manage.py updatedb"]),
        ("Which method prevents the N+1 query problem for ForeignKey relationships in Django ORM?", "select_related()", ["select_related()", "only()", "defer()", "distinct()"]),
        ("What is the default primary key type configured in Django 4.2+?", "BigAutoField (64-bit integer)", ["BigAutoField (64-bit integer)", "SmallAutoField", "UUIDField", "CharField"]),
    ]

    for idx, (qtext, correct, choices) in enumerate(q_data, start=1):
        q, _ = Question.objects.get_or_create(
            quiz=quiz1,
            text=qtext,
            defaults={'question_type': Question.SINGLE, 'marks': 5, 'order': idx}
        )
        if not q.choices.exists():
            for c_text in choices:
                Choice.objects.create(question=q, text=c_text, is_correct=(c_text == correct))

    LiveQuizSession.objects.get_or_create(
        session_code='LIVE26',
        defaults={
            'quiz': quiz1,
            'host': teacher,
            'status': LiveQuizSession.STATUS_LIVE,
        }
    )

    # ==========================================
    # ACADEMICS SEEDING
    # ==========================================
    dept_cse, _ = Department.objects.get_or_create(
        code="CSE",
        defaults={
            'name': 'Department of Computer Science & Engineering',
            'head_of_department': 'Dr. Sarah Johnson',
            'description': 'Premier department dedicated to high-performance computing, software architecture, artificial intelligence, and cyber systems.'
        }
    )

    dept_ai, _ = Department.objects.get_or_create(
        code="AIDS",
        defaults={
            'name': 'Department of Artificial Intelligence & Data Science',
            'head_of_department': 'Prof. David Chen',
            'description': 'Pioneering cutting-edge research in deep learning, neural networks, predictive analytics, and natural language processing.'
        }
    )

    prog_btech, _ = Program.objects.get_or_create(
        name="Computer Science & Engineering",
        department=dept_cse,
        defaults={'degree_type': 'B.Tech', 'duration_years': 4}
    )

    prog_ai, _ = Program.objects.get_or_create(
        name="Artificial Intelligence & Machine Learning",
        department=dept_ai,
        defaults={'degree_type': 'B.Tech', 'duration_years': 4}
    )

    sem3, _ = Semester.objects.get_or_create(
        program=prog_btech,
        semester_number=3,
        academic_year="2026-2027",
        defaults={'start_date': date(2026, 8, 1), 'end_date': date(2026, 12, 20)}
    )

    # Student Academic Profile
    StudentAcademicProfile.objects.get_or_create(
        student=student,
        defaults={
            'roll_number': '2026-CSE-042',
            'department': dept_cse,
            'program': prog_btech,
            'current_semester': 3,
            'admission_year': 2025
        }
    )

    # Timetable entries
    timetable_slots = [
        (c1, sem3, 'Monday', time(9, 30), time(11, 0), 'Lab Complex 201', teacher),
        (c2, sem3, 'Monday', time(11, 30), time(13, 0), 'Seminar Hall A', teacher),
        (c1, sem3, 'Wednesday', time(10, 0), time(11, 30), 'Lecture Hall 104', teacher),
        (c3, sem3, 'Thursday', time(14, 0), time(15, 30), 'Cloud Lab 302', admin),
        (c2, sem3, 'Friday', time(9, 30), time(11, 0), 'Data Center Room B', teacher),
    ]

    for crs, sm, day, st, et, rm, inst in timetable_slots:
        Timetable.objects.get_or_create(
            course=crs, day=day, start_time=st,
            defaults={'semester': sm, 'end_time': et, 'room_number': rm, 'instructor': inst}
        )
    print("  ✅ Academics: Departments, Programs, Timetables configured")

    # Attendance records
    today = timezone.now().date()
    for i in range(1, 12):
        att_date = today - timedelta(days=i * 2)
        # Alternate present/late/absent for realistic stats
        status = 'Present' if i not in [4, 9] else ('Late' if i == 4 else 'Absent')
        Attendance.objects.get_or_create(
            student=student,
            course=c1,
            date=att_date,
            defaults={'status': status, 'remarks': 'Class participation recorded'}
        )
    print("  ✅ Academics: Student attendance records populated")

    # ==========================================
    # HOSTELS SEEDING
    # ==========================================
    h_boys, _ = Hostel.objects.get_or_create(
        name="Aryabhata Hall of Residence",
        defaults={
            'hostel_type': 'Boys',
            'warden_name': 'Prof. Rajesh Sharma',
            'warden_phone': '+91 98765 43210',
            'warden_email': 'warden.aryabhata@smartlms.io',
            'address': 'West Campus Housing Zone, Sector 4',
            'description': 'Modern student residence with 24/7 power backup, Wi-Fi, gym, study lounge, and indoor badminton court.'
        }
    )

    h_girls, _ = Hostel.objects.get_or_create(
        name="Sarojini Naidu Hall",
        defaults={
            'hostel_type': 'Girls',
            'warden_name': 'Dr. Sunita Verma',
            'warden_phone': '+91 98765 43211',
            'warden_email': 'warden.sarojini@smartlms.io',
            'address': 'East Campus Garden View Avenue, Sector 2',
            'description': 'Secure multi-story residential complex equipped with biometrics, solar heaters, library reading room, and cafeteria.'
        }
    )

    # Rooms
    r1, _ = Room.objects.get_or_create(
        hostel=h_boys, room_number="101",
        defaults={'floor': 1, 'room_type': 'Single', 'capacity': 1, 'current_occupancy': 1, 'fee_per_semester': 35000.00}
    )
    r2, _ = Room.objects.get_or_create(
        hostel=h_boys, room_number="204",
        defaults={'floor': 2, 'room_type': 'Double', 'capacity': 2, 'current_occupancy': 1, 'fee_per_semester': 24000.00}
    )
    r3, _ = Room.objects.get_or_create(
        hostel=h_boys, room_number="305",
        defaults={'floor': 3, 'room_type': 'Triple', 'capacity': 3, 'current_occupancy': 0, 'fee_per_semester': 18000.00}
    )
    r4, _ = Room.objects.get_or_create(
        hostel=h_girls, room_number="102",
        defaults={'floor': 1, 'room_type': 'Double', 'capacity': 2, 'current_occupancy': 1, 'fee_per_semester': 24000.00}
    )

    # Allocate Room 204 to student Alex
    HostelAllocation.objects.get_or_create(
        student=student,
        room=r2,
        defaults={
            'status': 'Allocated',
            'allocated_date': date(2026, 8, 10),
            'remarks': 'Assigned Bed A in Double Sharing Room.'
        }
    )
    print("  ✅ Hostels: Buildings, Rooms, and Student Allocation active")

    # ==========================================
    # FEES & PAYMENTS SEEDING
    # ==========================================
    fc_tuition, _ = FeeCategory.objects.get_or_create(
        name="Tuition & Academic Fee",
        defaults={'description': 'Covers lectures, laboratory access, cloud infrastructure, and examination costs.'}
    )
    fc_hostel, _ = FeeCategory.objects.get_or_create(
        name="Hostel & Residential Fee",
        defaults={'description': 'Covers room accommodation, utilities, internet, and maintenance.'}
    )
    fc_exam, _ = FeeCategory.objects.get_or_create(
        name="Examination & Certification Fee",
        defaults={'description': 'Mid-semester and end-semester university evaluation fees.'}
    )

    # Invoice 1: Paid Tuition Fee
    inv1, inv1_created = FeeInvoice.objects.get_or_create(
        student=student,
        title="Semester 3 Comprehensive Tuition Fee (Fall 2026)",
        defaults={
            'category': fc_tuition,
            'amount': 45000.00,
            'due_date': date(2026, 8, 15),
            'status': 'Paid'
        }
    )
    if inv1_created or not inv1.payments.exists():
        Payment.objects.create(
            invoice=inv1,
            student=student,
            amount_paid=45000.00,
            payment_method='NetBanking',
            notes='Paid via HDFC Internet Banking'
        )

    # Invoice 2: Unpaid Hostel Fee
    FeeInvoice.objects.get_or_create(
        student=student,
        title="Hostel Accommodation Dues - Aryabhata Hall (Room 204)",
        defaults={
            'category': fc_hostel,
            'amount': 24000.00,
            'due_date': timezone.now().date() + timedelta(days=14),
            'status': 'Unpaid'
        }
    )

    # Invoice 3: Exam Fee
    FeeInvoice.objects.get_or_create(
        student=student,
        title="Semester 3 Mid-Term Examination Registration Fee",
        defaults={
            'category': fc_exam,
            'amount': 2500.00,
            'due_date': timezone.now().date() + timedelta(days=21),
            'status': 'Unpaid'
        }
    )
    print("  ✅ Fees: Categories, Invoices, and Payment Receipts populated")

    # ==========================================
    # CAMPUS ANNOUNCEMENTS SEEDING
    # ==========================================
    from academics.models import Announcement
    Announcement.objects.get_or_create(
        title="Mid-Term Examination Datesheet Published (Fall 2026)",
        defaults={
            'category': 'Exam',
            'priority': 'High',
            'content': "The theoretical and practical examination schedule for all B.Tech and BCA semesters has been uploaded. Please ensure all admit cards are downloaded prior to Monday.",
            'posted_by': teacher,
            'is_active': True,
        }
    )
    Announcement.objects.get_or_create(
        title="Hostel Annual Room Inspection & Wi-Fi Router Upgrade",
        defaults={
            'category': 'Hostel',
            'priority': 'Normal',
            'content': "Wi-Fi access points in Aryabhata and Gargi Halls will be upgraded to 1 Gbps fiber on Saturday from 10:00 AM to 2:00 PM. Wardens will also conduct routine room inspections.",
            'posted_by': teacher,
            'is_active': True,
        }
    )
    Announcement.objects.get_or_create(
        title="Semester Fee Payment Portal Open — Settle Dues to Avoid Late Penalty",
        defaults={
            'category': 'Fees',
            'priority': 'Urgent',
            'content': "Students are reminded to settle their outstanding accommodation and tuition dues via the instant Quick Pay digital portal before the end of the month.",
            'posted_by': teacher,
            'is_active': True,
        }
    )
    Announcement.objects.get_or_create(
        title="Guest Lecture on AI & System Design with Industry Leaders",
        defaults={
            'category': 'Academic',
            'priority': 'Normal',
            'content': "Join us this Friday at 3:00 PM in the Main Auditorium for an interactive keynote on Building Resilient Distributed Systems. Attendance will be recorded.",
            'posted_by': teacher,
            'is_active': True,
        }
    )
    print("  ✅ Campus Announcements: High-priority notices & broadcast alerts populated")

    print("\n🎉 Complete Smart LMS Campus Ecosystem Seeded!")
    print("--------------------------------------------------")
    print("🔑 Login Credentials:")
    print("   • Admin:      admin          / admin123")
    print("   • Teacher:    teacher_sarah  / teacher123")
    print("   • Student:    student_alex   / student123")
    print("--------------------------------------------------")

if __name__ == '__main__':
    seed_data()
