from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegisterForm, ProfileUpdateForm
from .models import User


def register(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Welcome to Smart LMS, {user.first_name or user.username}!')
            return redirect('dashboard')
    else:
        form = RegisterForm()
    return render(request, 'accounts/register.html', {'form': form})


class CustomLoginView(LoginView):
    template_name = 'accounts/login.html'
    redirect_authenticated_user = True


class CustomLogoutView(LogoutView):
    next_page = '/'


@login_required
def profile_view(request):
    if request.method == 'POST':
        form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('accounts:profile')
    else:
        form = ProfileUpdateForm(instance=request.user)
    return render(request, 'accounts/profile.html', {'form': form})


@login_required
def report_card(request, user_id=None):
    """
    Student Report Card — full academic performance summary.
    Students view their own; teachers can view any student's card.
    """
    from quizzes.models import QuizAttempt
    from assignments.models import Submission
    from courses.models import Enrollment, LessonProgress
    from academics.models import Attendance
    from fees.models import FeeInvoice

    if user_id and (request.user.is_teacher() or request.user.is_staff):
        student = User.objects.get(pk=user_id)
    else:
        student = request.user

    # --- Courses & Progress ---
    enrollments = Enrollment.objects.filter(student=student).select_related('course')
    course_data = []
    for enr in enrollments:
        total_lessons = enr.course.lessons.count()
        completed = LessonProgress.objects.filter(
            student=student, lesson__course=enr.course, completed=True
        ).count()
        pct = round(completed / total_lessons * 100, 1) if total_lessons > 0 else 0
        course_data.append({
            'course': enr.course,
            'total': total_lessons,
            'completed': completed,
            'pct': pct,
        })

    # --- Assignments ---
    submissions = Submission.objects.filter(student=student).select_related('assignment__course').order_by('-submitted_at')
    graded = [s for s in submissions if s.grade is not None]
    avg_grade = round(sum(s.grade for s in graded) / len(graded), 1) if graded else None

    # --- Quizzes ---
    quiz_attempts = QuizAttempt.objects.filter(
        student=student, completed_at__isnull=False
    ).select_related('quiz__course').order_by('-completed_at')
    passed_count = sum(1 for a in quiz_attempts if a.passed())
    avg_quiz_pct = (
        round(sum(a.percentage() for a in quiz_attempts) / len(quiz_attempts), 1)
        if quiz_attempts else None
    )

    # --- Attendance ---
    total_att = Attendance.objects.filter(student=student).count()
    present_att = Attendance.objects.filter(student=student, status__in=['Present', 'Late']).count()
    att_pct = round(present_att / total_att * 100, 1) if total_att > 0 else 0

    # --- Fees ---
    invoices = FeeInvoice.objects.filter(student=student).select_related('category')
    total_dues = sum(inv.remaining_due() for inv in invoices if inv.status != 'Paid')

    # --- Overall GPA-like score (0-10) ---
    score_components = []
    if avg_grade is not None:
        # normalize to 10 based on first graded submission's max marks (or 100)
        max_m = graded[0].assignment.max_marks if graded else 100
        score_components.append(min(avg_grade / max_m * 10, 10))
    if avg_quiz_pct is not None:
        score_components.append(avg_quiz_pct / 10)
    if att_pct:
        score_components.append(att_pct / 10)
    overall = round(sum(score_components) / len(score_components), 2) if score_components else 0

    return render(request, 'accounts/report_card.html', {
        'student': student,
        'course_data': course_data,
        'submissions': submissions[:8],
        'graded_count': len(graded),
        'avg_grade': avg_grade,
        'quiz_attempts': quiz_attempts[:8],
        'passed_count': passed_count,
        'avg_quiz_pct': avg_quiz_pct,
        'att_pct': att_pct,
        'present_att': present_att,
        'total_att': total_att,
        'total_dues': total_dues,
        'invoices': invoices,
        'overall': overall,
    })

