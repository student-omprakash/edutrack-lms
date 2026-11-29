from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.db import transaction
from django.db.models import Sum, Count, Avg
from .models import Quiz, Question, Choice, QuizAttempt, QuizAnswer
from .forms import QuizForm, QuestionForm
from courses.models import Course, Enrollment


@login_required
def quiz_list(request):
    if request.user.is_teacher():
        quizzes = Quiz.objects.filter(course__teacher=request.user).select_related('course').order_by('-created_at')
        return render(request, 'quizzes/quiz_list.html', {
            'quizzes': quizzes,
            'is_teacher': True
        })
    else:
        enrolled_courses = Enrollment.objects.filter(student=request.user).values_list('course_id', flat=True)
        quizzes = Quiz.objects.filter(course_id__in=enrolled_courses).select_related('course').order_by('-created_at')
        attempted_ids = list(QuizAttempt.objects.filter(
            student=request.user, completed_at__isnull=False
        ).values_list('quiz_id', flat=True))
        return render(request, 'quizzes/quiz_list.html', {
            'quizzes': quizzes,
            'attempted_ids': attempted_ids,
            'is_teacher': False
        })


@login_required
def quiz_detail(request, pk):
    quiz = get_object_or_404(Quiz, pk=pk)
    questions = quiz.questions.prefetch_related('choices').all()
    
    attempts = None
    if not request.user.is_teacher():
        attempts = QuizAttempt.objects.filter(quiz=quiz, student=request.user, completed_at__isnull=False).order_by('-completed_at')
        
    all_attempts = None
    if request.user.is_teacher() and (quiz.course.teacher == request.user or request.user.is_staff):
        all_attempts = QuizAttempt.objects.filter(quiz=quiz, completed_at__isnull=False).select_related('student').order_by('-completed_at')
        
    return render(request, 'quizzes/quiz_detail.html', {
        'quiz': quiz,
        'questions': questions,
        'attempts': attempts,
        'all_attempts': all_attempts,
        'question_count': questions.count()
    })


@login_required
def create_quiz(request, course_pk):
    course = get_object_or_404(Course, pk=course_pk, teacher=request.user)
    if request.method == 'POST':
        form = QuizForm(request.POST)
        if form.is_valid():
            quiz = form.save(commit=False)
            quiz.course = course
            quiz.save()
            messages.success(request, f'Quiz "{quiz.title}" created! Now add your questions.')
            return redirect('quizzes:add_question', quiz_pk=quiz.pk)
    else:
        form = QuizForm()
    return render(request, 'quizzes/quiz_form.html', {'form': form, 'course': course})


@login_required
def add_question(request, quiz_pk):
    quiz = get_object_or_404(Quiz, pk=quiz_pk, course__teacher=request.user)
    if request.method == 'POST':
        q_text = request.POST.get('question_text', '').strip()
        q_marks = request.POST.get('marks', 1)
        q_type = request.POST.get('question_type', 'single')
        
        if q_text:
            try:
                marks_int = int(q_marks)
            except ValueError:
                marks_int = 1
                
            q_order = quiz.questions.count() + 1
            question = Question.objects.create(
                quiz=quiz,
                text=q_text,
                marks=marks_int,
                question_type=q_type,
                order=q_order
            )
            
            # Extract choices
            choice_texts = request.POST.getlist('choice_text')
            correct_choices = request.POST.getlist('correct_choice')
            
            for idx, text in enumerate(choice_texts):
                if text.strip():
                    Choice.objects.create(
                        question=question,
                        text=text.strip(),
                        is_correct=(str(idx) in correct_choices)
                    )
            
            messages.success(request, 'Question added successfully!')
            if 'add_another' in request.POST:
                return redirect('quizzes:add_question', quiz_pk=quiz.pk)
            return redirect('quizzes:quiz_detail', pk=quiz.pk)
        else:
            messages.error(request, 'Please provide question text.')
            
    questions = quiz.questions.prefetch_related('choices').all()
    return render(request, 'quizzes/add_question.html', {
        'quiz': quiz,
        'questions': questions
    })


@login_required
def take_quiz(request, pk):
    quiz = get_object_or_404(Quiz, pk=pk)
    
    # Check enrollment for students; teachers and staff can always test/take quizzes
    is_instructor_or_staff = request.user.is_teacher() or request.user.is_staff or quiz.course.teacher == request.user
    if not is_instructor_or_staff:
        if not Enrollment.objects.filter(student=request.user, course=quiz.course).exists():
            messages.error(request, 'You must be enrolled in this course to take the quiz.')
            return redirect('courses:course_detail', pk=quiz.course.pk)
        
    questions = quiz.questions.prefetch_related('choices').all()
    if not questions.exists():
        messages.warning(request, 'This quiz does not have any questions yet.')
        return redirect('quizzes:quiz_detail', pk=pk)

    if request.method == 'POST':
        with transaction.atomic():
            total_possible = sum(q.marks for q in questions)
            attempt = QuizAttempt.objects.create(
                quiz=quiz,
                student=request.user,
                total_marks=total_possible
            )
            earned_score = 0
            
            for question in questions:
                answer = QuizAnswer.objects.create(attempt=attempt, question=question)
                # Form field name pattern in template is choice_<question.pk>
                selected_ids = request.POST.getlist(f'choice_{question.pk}')
                if not selected_ids:
                    # fallback to question_<question.pk>
                    selected_ids = request.POST.getlist(f'question_{question.pk}')
                    
                if selected_ids:
                    selected_choices = Choice.objects.filter(pk__in=selected_ids, question=question)
                    answer.selected_choices.set(selected_choices)
                    
                    correct_ids = set(str(c_id) for c_id in question.choices.filter(is_correct=True).values_list('pk', flat=True))
                    user_ids = set(str(x) for x in selected_ids)
                    
                    if correct_ids and user_ids == correct_ids:
                        answer.is_correct = True
                        earned_score += question.marks
                answer.save()
                
            attempt.score = earned_score
            attempt.completed_at = timezone.now()
            attempt.save()
            
            messages.success(request, 'Quiz submitted successfully!')
            return redirect('quizzes:quiz_result', pk=attempt.pk)

    return render(request, 'quizzes/take_quiz.html', {
        'quiz': quiz,
        'questions': questions
    })


@login_required
def quiz_result(request, pk):
    attempt = get_object_or_404(QuizAttempt, pk=pk)
    if attempt.student != request.user and not request.user.is_teacher() and not request.user.is_staff:
        messages.error(request, 'You do not have permission to view this quiz result.')
        return redirect('quizzes:quiz_list')
        
    answers = attempt.answers.select_related('question').prefetch_related('selected_choices', 'question__choices')
    return render(request, 'quizzes/quiz_result.html', {
        'attempt': attempt,
        'quiz': attempt.quiz,
        'answers': answers,
        'percentage': attempt.percentage(),
        'passed': attempt.passed(),
    })


@login_required
def quiz_results_teacher(request, pk):
    quiz = get_object_or_404(Quiz, pk=pk)
    if quiz.course.teacher != request.user and not request.user.is_staff:
        messages.error(request, 'Access denied.')
        return redirect('quizzes:quiz_list')
        
    attempts = QuizAttempt.objects.filter(quiz=quiz, completed_at__isnull=False).select_related('student').order_by('-completed_at')
    avg_score = 0
    if attempts.exists():
        avg_score = round(sum(a.percentage() for a in attempts) / attempts.count(), 1)
        
    return render(request, 'quizzes/quiz_results_teacher.html', {
        'quiz': quiz,
        'attempts': attempts,
        'avg_score': avg_score,
    })


@login_required
def leaderboard(request):
    """
    Global quiz leaderboard — ranked by total score across all quizzes.
    """
    from accounts.models import User
    from django.db.models import Sum, Count, Avg

    # Aggregate per-student stats
    student_stats = (
        QuizAttempt.objects
        .filter(completed_at__isnull=False)
        .values('student__id', 'student__username', 'student__first_name', 'student__last_name')
        .annotate(
            total_score=Sum('score'),
            total_marks=Sum('total_marks'),
            attempts=Count('id'),
            avg_pct=Avg('score') * 100,  # rough avg
        )
        .order_by('-total_score', '-attempts')
    )

    # Build leaderboard entries with percentage
    board = []
    for s in student_stats:
        total_m = s['total_marks'] or 0
        total_s = s['total_score'] or 0
        pct = round((total_s / total_m * 100), 1) if total_m > 0 else 0
        passed = QuizAttempt.objects.filter(
            student_id=s['student__id'],
            completed_at__isnull=False
        ).count()
        passes = sum(
            1 for a in QuizAttempt.objects.filter(
                student_id=s['student__id'],
                completed_at__isnull=False
            ) if a.passed()
        )
        board.append({
            'username': s['student__username'],
            'full_name': (
                f"{s['student__first_name']} {s['student__last_name']}".strip()
                or s['student__username']
            ),
            'student_id': s['student__id'],
            'total_score': int(total_s),
            'total_marks': int(total_m),
            'attempts': s['attempts'],
            'passes': passes,
            'pct': pct,
        })

    board.sort(key=lambda x: (-x['total_score'], -x['pct']))

    return render(request, 'quizzes/leaderboard.html', {
        'board': board,
        'current_user_id': request.user.id,
    })

