from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import Assignment, Submission
from .forms import AssignmentForm, SubmissionForm, GradeForm
from courses.models import Course, Enrollment


@login_required
def assignment_list(request):
    if request.user.is_teacher():
        assignments = Assignment.objects.filter(course__teacher=request.user).order_by('-created_at')
        return render(request, 'assignments/assignment_list.html', {
            'assignments': assignments,
            'is_teacher': True
        })
    else:
        enrolled_courses = Enrollment.objects.filter(student=request.user).values_list('course_id', flat=True)
        assignments = Assignment.objects.filter(course_id__in=enrolled_courses).order_by('due_date')
        submitted_ids = list(Submission.objects.filter(student=request.user).values_list('assignment_id', flat=True))
        return render(request, 'assignments/assignment_list.html', {
            'assignments': assignments,
            'submitted_ids': submitted_ids,
            'is_teacher': False
        })


@login_required
def assignment_detail(request, pk):
    assignment = get_object_or_404(Assignment, pk=pk)
    submission = None
    if not request.user.is_teacher():
        submission = Submission.objects.filter(assignment=assignment, student=request.user).first()
    
    submissions = None
    if request.user.is_teacher() and assignment.course.teacher == request.user:
        submissions = Submission.objects.filter(assignment=assignment).select_related('student').order_by('-submitted_at')
        
    is_overdue = timezone.now() > assignment.due_date
    return render(request, 'assignments/assignment_detail.html', {
        'assignment': assignment,
        'submission': submission,
        'submissions': submissions,
        'is_overdue': is_overdue,
    })


@login_required
def create_assignment(request, course_pk):
    course = get_object_or_404(Course, pk=course_pk, teacher=request.user)
    if request.method == 'POST':
        form = AssignmentForm(request.POST)
        if form.is_valid():
            assignment = form.save(commit=False)
            assignment.course = course
            assignment.save()
            messages.success(request, f'Assignment "{assignment.title}" created successfully!')
            return redirect('assignments:assignment_detail', pk=assignment.pk)
    else:
        form = AssignmentForm()
    return render(request, 'assignments/assignment_form.html', {
        'form': form,
        'course': course,
        'title': 'Create Assignment'
    })


@login_required
def edit_assignment(request, pk):
    assignment = get_object_or_404(Assignment, pk=pk, course__teacher=request.user)
    if request.method == 'POST':
        form = AssignmentForm(request.POST, instance=assignment)
        if form.is_valid():
            form.save()
            messages.success(request, 'Assignment updated successfully!')
            return redirect('assignments:assignment_detail', pk=pk)
    else:
        form = AssignmentForm(instance=assignment)
    return render(request, 'assignments/assignment_form.html', {
        'form': form,
        'course': assignment.course,
        'title': 'Edit Assignment'
    })


@login_required
def submit_assignment(request, pk):
    assignment = get_object_or_404(Assignment, pk=pk)
    if not Enrollment.objects.filter(student=request.user, course=assignment.course).exists() and not request.user.is_staff:
        messages.error(request, 'You must be enrolled in this course to submit assignments.')
        return redirect('assignments:assignment_list')
        
    existing = Submission.objects.filter(assignment=assignment, student=request.user).first()
    if request.method == 'POST':
        form = SubmissionForm(request.POST, request.FILES, instance=existing)
        if form.is_valid():
            submission = form.save(commit=False)
            submission.assignment = assignment
            submission.student = request.user
            submission.save()
            messages.success(request, 'Assignment submitted successfully!')
            return redirect('assignments:assignment_detail', pk=pk)
    else:
        form = SubmissionForm(instance=existing)
        
    return render(request, 'assignments/submit_assignment.html', {
        'form': form,
        'assignment': assignment,
        'existing': existing
    })


@login_required
def grade_submission(request, pk):
    submission = get_object_or_404(Submission, pk=pk)
    if submission.assignment.course.teacher != request.user and not request.user.is_superuser:
        messages.error(request, 'You do not have permission to grade this submission.')
        return redirect('assignments:assignment_list')
        
    if request.method == 'POST':
        form = GradeForm(request.POST, instance=submission)
        if form.is_valid():
            grade_val = form.cleaned_data.get('grade')
            if grade_val is not None and (grade_val < 0 or grade_val > submission.assignment.max_marks):
                messages.error(request, f'Grade must be between 0 and {submission.assignment.max_marks}.')
            else:
                form.save()
                messages.success(request, f'Grade saved for {submission.student.get_full_name() or submission.student.username}!')
                return redirect('assignments:assignment_detail', pk=submission.assignment.pk)
    else:
        form = GradeForm(instance=submission)
        
    return render(request, 'assignments/grade_submission.html', {
        'form': form,
        'submission': submission,
    })
