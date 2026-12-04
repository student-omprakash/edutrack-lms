from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from django.http import JsonResponse
from django.utils import timezone
from django.db import connection
from courses.models import Course, Enrollment, Lesson, LessonProgress
from assignments.models import Assignment, Submission
from quizzes.models import Quiz, QuizAttempt, LiveQuizSession
from academics.models import StudentAcademicProfile, Attendance
from hostels.models import HostelAllocation
from fees.models import FeeInvoice, Payment


def home(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'home.html')


@login_required
def dashboard(request):
    user = request.user
    context = {}

    if user.is_teacher():
        my_courses = Course.objects.filter(teacher=user).order_by('-created_at')
        total_students = Enrollment.objects.filter(course__teacher=user).count()
        pending_assignments = Submission.objects.filter(
            assignment__course__teacher=user, grade__isnull=True
        ).count()
        recent_submissions = Submission.objects.filter(
            assignment__course__teacher=user
        ).select_related('student', 'assignment', 'assignment__course').order_by('-submitted_at')[:5]
        
        pending_hostel_requests = HostelAllocation.objects.filter(status='Pending').count()
        total_collected = sum(p.amount_paid for p in Payment.objects.all())
        
        context = {
            'my_courses': my_courses,
            'total_students': total_students,
            'pending_assignments': pending_assignments,
            'total_courses': my_courses.count(),
            'recent_submissions': recent_submissions,
            'pending_hostel_requests': pending_hostel_requests,
            'total_collected': total_collected,
        }
    else:
        enrollments = Enrollment.objects.filter(student=user).select_related('course', 'course__teacher')
        
        # Calculate progress for each enrolled course
        course_data = []
        for enr in enrollments:
            total_lessons = Lesson.objects.filter(course=enr.course).count()
            completed_lessons = LessonProgress.objects.filter(
                student=user, lesson__course=enr.course, completed=True
            ).count()
            pct = int((completed_lessons / total_lessons * 100)) if total_lessons > 0 else 0
            course_data.append({
                'enrollment': enr,
                'course': enr.course,
                'total_lessons': total_lessons,
                'completed_lessons': completed_lessons,
                'progress_pct': pct,
            })
            
        submitted_assignments = Submission.objects.filter(student=user).select_related('assignment', 'assignment__course').order_by('-submitted_at')[:5]
        quiz_attempts = QuizAttempt.objects.filter(student=user, completed_at__isnull=False).select_related('quiz', 'quiz__course').order_by('-completed_at')[:5]
        
        total_attempts = QuizAttempt.objects.filter(student=user, completed_at__isnull=False).count()
        passed_attempts = sum(1 for a in QuizAttempt.objects.filter(student=user, completed_at__isnull=False) if a.passed())

        # Academics & Attendance
        academic_profile = StudentAcademicProfile.objects.filter(student=user).select_related('department', 'program').first()
        total_classes = Attendance.objects.filter(student=user).count()
        attended_classes = Attendance.objects.filter(student=user, status__in=['Present', 'Late']).count()
        attendance_pct = round((attended_classes / total_classes * 100), 1) if total_classes > 0 else 0

        # Hostel
        hostel_allocation = HostelAllocation.objects.filter(
            student=user, status__in=['Allocated', 'Pending']
        ).select_related('room', 'room__hostel').first()

        # Fees
        invoices = FeeInvoice.objects.filter(student=user).prefetch_related('payments')
        unpaid_dues = sum(inv.remaining_due() for inv in invoices if inv.status != 'Paid')

        context = {
            'enrolled_courses': enrollments,
            'course_data': course_data,
            'submitted_assignments': submitted_assignments,
            'total_submissions': Submission.objects.filter(student=user).count(),
            'quiz_attempts': quiz_attempts,
            'total_attempts': total_attempts,
            'passed_attempts': passed_attempts,
            'total_enrolled': enrollments.count(),
            'academic_profile': academic_profile,
            'attendance_pct': attendance_pct,
            'total_classes': total_classes,
            'hostel_allocation': hostel_allocation,
            'unpaid_dues': unpaid_dues,
        }

    return render(request, 'dashboard/dashboard.html', context)


def api_health(request):
    """REST JSON health-check & live ORM telemetry endpoint."""
    db_ok = True
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            cursor.fetchone()
    except Exception:
        db_ok = False

    User = get_user_model()
    return JsonResponse({
        'status': 'healthy' if db_ok else 'degraded',
        'application': 'EduTrack Smart LMS',
        'database': 'connected' if db_ok else 'error',
        'timestamp': timezone.now().isoformat(),
        'metrics': {
            'users': User.objects.count(),
            'active_courses': Course.objects.filter(is_active=True).count(),
            'quizzes': Quiz.objects.count(),
            'completed_quiz_attempts': QuizAttempt.objects.filter(completed_at__isnull=False).count(),
            'active_live_quiz_sessions': LiveQuizSession.objects.filter(status=LiveQuizSession.STATUS_LIVE).count(),
            'assignments': Assignment.objects.count(),
        },
    }, status=200 if db_ok else 503)
