from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.utils import timezone
from django.http import JsonResponse
from .models import Course, Enrollment, Lesson, LessonProgress
from .forms import CourseForm, LessonForm


def course_list(request):
    query = request.GET.get('q', '')
    courses = Course.objects.filter(is_active=True).order_by('-created_at')
    if query:
        courses = courses.filter(Q(title__icontains=query) | Q(description__icontains=query))
    enrolled_ids = []
    if request.user.is_authenticated:
        enrolled_ids = Enrollment.objects.filter(student=request.user).values_list('course_id', flat=True)
    return render(request, 'courses/course_list.html', {
        'courses': courses,
        'query': query,
        'enrolled_ids': enrolled_ids
    })


def course_detail(request, pk):
    course = get_object_or_404(Course, pk=pk, is_active=True)
    lessons = course.lessons.all()
    is_enrolled = False
    completed_lessons = []
    if request.user.is_authenticated:
        is_enrolled = Enrollment.objects.filter(student=request.user, course=course).exists()
        completed_lessons = list(LessonProgress.objects.filter(
            student=request.user, lesson__course=course, completed=True
        ).values_list('lesson_id', flat=True))
    progress = 0
    if lessons.exists() and is_enrolled:
        progress = int((len(completed_lessons) / lessons.count()) * 100)
    return render(request, 'courses/course_detail.html', {
        'course': course,
        'lessons': lessons,
        'is_enrolled': is_enrolled,
        'completed_lessons': completed_lessons,
        'progress': progress
    })


@login_required
def enroll_course(request, pk):
    course = get_object_or_404(Course, pk=pk, is_active=True)
    if request.user.is_teacher():
        messages.error(request, 'Teachers cannot enroll in courses.')
        return redirect('courses:course_detail', pk=pk)
    enrollment, created = Enrollment.objects.get_or_create(student=request.user, course=course)
    if created:
        messages.success(request, f'Successfully enrolled in {course.title}!')
    else:
        messages.info(request, 'You are already enrolled in this course.')
    return redirect('courses:course_detail', pk=pk)


# --- DYNAMIC ASYNC AJAX APIs ---

@login_required
def api_enroll_toggle(request, pk):
    course = get_object_or_404(Course, pk=pk, is_active=True)
    if request.user.is_teacher():
        return JsonResponse({'success': False, 'message': 'Instructors cannot enroll in courses.'}, status=403)
        
    enrollment, created = Enrollment.objects.get_or_create(student=request.user, course=course)
    total_enrolled = course.enrollments.count()
    
    return JsonResponse({
        'success': True,
        'is_enrolled': True,
        'total_enrolled': total_enrolled,
        'message': f'Enrolled in {course.title} successfully!'
    })


@login_required
def api_toggle_lesson(request, lesson_pk):
    lesson = get_object_or_404(Lesson, pk=lesson_pk)
    course = lesson.course
    
    if not Enrollment.objects.filter(student=request.user, course=course).exists() and not request.user.is_staff:
        return JsonResponse({'success': False, 'message': 'Must be enrolled to mark lessons.'}, status=403)
        
    progress, created = LessonProgress.objects.get_or_create(student=request.user, lesson=lesson)
    progress.completed = not progress.completed
    if progress.completed:
        progress.completed_at = timezone.now()
    else:
        progress.completed_at = None
    progress.save()
    
    total_lessons = course.lessons.count()
    completed_count = LessonProgress.objects.filter(student=request.user, lesson__course=course, completed=True).count()
    pct = int((completed_count / total_lessons * 100)) if total_lessons > 0 else 0
    
    return JsonResponse({
        'success': True,
        'lesson_id': lesson.pk,
        'completed': progress.completed,
        'completed_count': completed_count,
        'total_lessons': total_lessons,
        'progress_pct': pct,
        'message': f'Lesson marked as {"completed" if progress.completed else "incomplete"}.'
    })


def api_search_courses(request):
    q = request.GET.get('q', '').strip()
    courses = Course.objects.filter(is_active=True)
    if q:
        courses = courses.filter(Q(title__icontains=q) | Q(description__icontains=q))
        
    enrolled_ids = []
    if request.user.is_authenticated:
        enrolled_ids = list(Enrollment.objects.filter(student=request.user).values_list('course_id', flat=True))
        
    data = []
    for c in courses[:20]:
        data.append({
            'id': c.pk,
            'title': c.title,
            'description': c.description[:120] + '...' if len(c.description) > 120 else c.description,
            'teacher': c.teacher.get_full_name() or c.teacher.username,
            'thumbnail': c.thumbnail.url if c.thumbnail else None,
            'lessons_count': c.lessons.count(),
            'students_count': c.enrollments.count(),
            'is_enrolled': c.pk in enrolled_ids,
            'url': f'/courses/{c.pk}/'
        })
    return JsonResponse({'courses': data, 'count': len(data)})


@login_required
def create_course(request):
    if not request.user.is_teacher():
        messages.error(request, 'Only teachers can create courses.')
        return redirect('courses:course_list')
    if request.method == 'POST':
        form = CourseForm(request.POST, request.FILES)
        if form.is_valid():
            course = form.save(commit=False)
            course.teacher = request.user
            course.save()
            messages.success(request, f'Course "{course.title}" created successfully!')
            return redirect('courses:course_detail', pk=course.pk)
    else:
        form = CourseForm()
    return render(request, 'courses/course_form.html', {'form': form, 'title': 'Create Course'})


@login_required
def edit_course(request, pk):
    course = get_object_or_404(Course, pk=pk, teacher=request.user)
    if request.method == 'POST':
        form = CourseForm(request.POST, request.FILES, instance=course)
        if form.is_valid():
            form.save()
            messages.success(request, 'Course updated successfully!')
            return redirect('courses:course_detail', pk=pk)
    else:
        form = CourseForm(instance=course)
    return render(request, 'courses/course_form.html', {'form': form, 'title': 'Edit Course', 'course': course})


@login_required
def delete_course(request, pk):
    course = get_object_or_404(Course, pk=pk, teacher=request.user)
    if request.method == 'POST':
        title = course.title
        course.delete()
        messages.success(request, f'Course "{title}" deleted successfully!')
        return redirect('courses:course_list')
    return render(request, 'courses/course_confirm_delete.html', {'course': course})


@login_required
def add_lesson(request, course_pk):
    course = get_object_or_404(Course, pk=course_pk, teacher=request.user)
    if request.method == 'POST':
        form = LessonForm(request.POST)
        if form.is_valid():
            lesson = form.save(commit=False)
            lesson.course = course
            lesson.save()
            messages.success(request, f'Lesson "{lesson.title}" added!')
            return redirect('courses:course_detail', pk=course_pk)
    else:
        form = LessonForm()
    return render(request, 'courses/lesson_form.html', {'form': form, 'course': course})


@login_required
def mark_lesson_complete(request, lesson_pk):
    lesson = get_object_or_404(Lesson, pk=lesson_pk)
    if not Enrollment.objects.filter(student=request.user, course=lesson.course).exists():
        messages.error(request, 'You must be enrolled to mark lessons.')
        return redirect('courses:course_detail', pk=lesson.course.pk)
    progress, created = LessonProgress.objects.get_or_create(student=request.user, lesson=lesson)
    progress.completed = True
    progress.completed_at = timezone.now()
    progress.save()
    messages.success(request, f'Lesson "{lesson.title}" marked as complete!')
    return redirect('courses:course_detail', pk=lesson.course.pk)


@login_required
def my_courses(request):
    if request.user.is_teacher():
        courses = Course.objects.filter(teacher=request.user)
        return render(request, 'courses/my_courses.html', {'courses': courses, 'is_teacher': True})
    else:
        enrollments = Enrollment.objects.filter(student=request.user).select_related('course')
        return render(request, 'courses/my_courses.html', {'enrollments': enrollments, 'is_teacher': False})


@login_required
def course_certificate(request, pk):
    """Generate a verifiable course completion certificate & performance transcript."""
    from quizzes.models import QuizAttempt
    course = get_object_or_404(Course, pk=pk, is_active=True)
    is_enrolled = Enrollment.objects.filter(student=request.user, course=course).exists()
    if not is_enrolled and course.teacher != request.user and not request.user.is_staff:
        messages.error(request, 'Enroll in this course to view your completion certificate.')
        return redirect('courses:course_detail', pk=pk)

    total_lessons = course.lessons.count()
    completed_lessons = LessonProgress.objects.filter(
        student=request.user, lesson__course=course, completed=True
    ).count()
    progress_pct = int((completed_lessons / total_lessons) * 100) if total_lessons > 0 else 100

    course_attempts = QuizAttempt.objects.filter(
        student=request.user, quiz__course=course, completed_at__isnull=False
    )
    quiz_avg = (
        round(sum(a.percentage() for a in course_attempts) / course_attempts.count(), 1)
        if course_attempts.exists() else None
    )
    certificate_id = f"EDU-{course.pk:03d}-{request.user.pk:04d}"

    return render(request, 'courses/certificate.html', {
        'course': course,
        'student_user': request.user,
        'total_lessons': total_lessons,
        'completed_lessons': completed_lessons,
        'progress_pct': progress_pct,
        'is_completed': progress_pct >= 100,
        'quiz_avg': quiz_avg,
        'quiz_count': course_attempts.count(),
        'certificate_id': certificate_id,
        'issued_date': timezone.now(),
    })
