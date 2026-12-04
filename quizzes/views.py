import csv
import json
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse, HttpResponse
from django.utils import timezone
from django.utils.text import slugify
from django.db import transaction
from django.db.models import Sum, Count
from django.views.decorators.http import require_POST
from .models import Quiz, Question, Choice, QuizAttempt, QuizAnswer, LiveQuizSession
from .forms import QuizForm
from courses.models import Course, Enrollment


def _is_quiz_instructor(user, quiz):
    return user.is_staff or user.is_superuser or quiz.course.teacher == user


def _finalize_attempt(attempt, questions, post_data=None, auto_submitted=False):
    """Grade an in-progress QuizAttempt atomically from POST data or autosaved answers."""
    with transaction.atomic():
        total_possible = sum(q.marks for q in questions)
        attempt.total_marks = total_possible
        earned_score = 0

        for question in questions:
            answer, _ = QuizAnswer.objects.get_or_create(attempt=attempt, question=question)
            if post_data is not None:
                selected_ids = post_data.getlist(f'choice_{question.pk}')
                if not selected_ids:
                    selected_ids = post_data.getlist(f'question_{question.pk}')
                if selected_ids:
                    selected_choices = Choice.objects.filter(pk__in=selected_ids, question=question)
                    answer.selected_choices.set(selected_choices)
                else:
                    # Only clear if this is an explicit form submission with POST data
                    answer.selected_choices.clear()

            user_ids = set(answer.selected_choices.values_list('pk', flat=True))
            correct_ids = set(question.choices.filter(is_correct=True).values_list('pk', flat=True))
            answer.is_correct = bool(correct_ids and user_ids == correct_ids)
            if answer.is_correct:
                earned_score += question.marks
            answer.save()

        now = timezone.now()
        elapsed = max(1, int((now - attempt.started_at).total_seconds()))
        max_secs = attempt.quiz.time_limit * 60
        attempt.score = earned_score
        attempt.completed_at = now
        attempt.time_taken_seconds = min(elapsed, max_secs) if max_secs > 0 else elapsed
        attempt.auto_submitted = auto_submitted
        attempt.save()
    return attempt


def _compute_quiz_analytics(quiz, attempts_qs):
    """Compute summary metrics and per-question accuracy for a quiz's completed attempts."""
    attempts_list = list(attempts_qs)
    total_attempts = len(attempts_list)
    if total_attempts == 0:
        return {
            'total_attempts': 0,
            'passed_count': 0,
            'pass_rate': 0,
            'avg_score': 0,
            'highest_score': 0,
            'avg_time_display': '0s',
            'question_stats': [],
        }

    passed_count = sum(1 for a in attempts_list if a.passed())
    avg_score = round(sum(a.percentage() for a in attempts_list) / total_attempts, 1)
    highest_score = max(a.percentage() for a in attempts_list)
    avg_secs = int(sum(a.time_taken_seconds or 0 for a in attempts_list) / total_attempts)
    mins, rem = divmod(avg_secs, 60)
    avg_time_display = f"{mins}m {rem}s" if mins else f"{rem}s"

    attempt_ids = [a.pk for a in attempts_list]
    question_stats = []
    for q in quiz.questions.all().order_by('order'):
        q_answers = QuizAnswer.objects.filter(attempt_id__in=attempt_ids, question=q)
        answered_total = q_answers.count()
        correct_total = q_answers.filter(is_correct=True).count()
        accuracy = round((correct_total / answered_total) * 100, 1) if answered_total > 0 else 0
        question_stats.append({
            'id': q.pk,
            'order': q.order,
            'text': q.text,
            'marks': q.marks,
            'answered_total': answered_total,
            'correct_total': correct_total,
            'accuracy': accuracy,
        })

    return {
        'total_attempts': total_attempts,
        'passed_count': passed_count,
        'pass_rate': round((passed_count / total_attempts) * 100, 1),
        'avg_score': avg_score,
        'highest_score': highest_score,
        'avg_time_display': avg_time_display,
        'question_stats': question_stats,
    }


@login_required
def quiz_list(request):
    live_sessions = LiveQuizSession.objects.filter(status=LiveQuizSession.STATUS_LIVE).select_related('quiz', 'quiz__course', 'host')
    if request.user.is_teacher():
        quizzes = Quiz.objects.filter(course__teacher=request.user).select_related('course').order_by('-created_at')
        my_courses = Course.objects.filter(teacher=request.user, is_active=True)
        my_live_sessions = live_sessions.filter(quiz__course__teacher=request.user)
        return render(request, 'quizzes/quiz_list.html', {
            'quizzes': quizzes,
            'is_teacher': True,
            'my_courses': my_courses,
            'live_sessions': my_live_sessions,
        })

    enrolled_courses = Enrollment.objects.filter(student=request.user).values_list('course_id', flat=True)
    quizzes = Quiz.objects.filter(course_id__in=enrolled_courses).select_related('course').order_by('-created_at')
    attempted_ids = list(QuizAttempt.objects.filter(
        student=request.user, completed_at__isnull=False
    ).values_list('quiz_id', flat=True))
    student_live_sessions = live_sessions.filter(quiz__course_id__in=enrolled_courses)
    return render(request, 'quizzes/quiz_list.html', {
        'quizzes': quizzes,
        'attempted_ids': attempted_ids,
        'is_teacher': False,
        'live_sessions': student_live_sessions,
    })


@login_required
def quiz_detail(request, pk):
    quiz = get_object_or_404(Quiz, pk=pk)
    questions = quiz.questions.prefetch_related('choices').all()

    attempts = None
    if not request.user.is_teacher():
        attempts = QuizAttempt.objects.filter(quiz=quiz, student=request.user, completed_at__isnull=False).order_by('-completed_at')

    all_attempts = None
    active_live_session = quiz.live_sessions.filter(status=LiveQuizSession.STATUS_LIVE).first()
    if request.user.is_teacher() and _is_quiz_instructor(request.user, quiz):
        all_attempts = QuizAttempt.objects.filter(quiz=quiz, completed_at__isnull=False).select_related('student').order_by('-completed_at')

    return render(request, 'quizzes/quiz_detail.html', {
        'quiz': quiz,
        'questions': questions,
        'attempts': attempts,
        'all_attempts': all_attempts,
        'active_live_session': active_live_session,
        'question_count': questions.count()
    })


@login_required
def create_quiz_hub(request):
    """Allow teachers to create a quiz by picking any of their active courses."""
    if not request.user.is_teacher() and not request.user.is_staff:
        messages.error(request, 'Only instructors can create quizzes.')
        return redirect('quizzes:quiz_list')

    courses = Course.objects.filter(teacher=request.user, is_active=True)
    if not courses.exists():
        messages.warning(request, 'Create a course first before creating a quiz.')
        return redirect('courses:course_create')

    if request.method == 'POST':
        course_id = request.POST.get('course_id')
        course = get_object_or_404(Course, pk=course_id, teacher=request.user)
        form = QuizForm(request.POST)
        if form.is_valid():
            quiz = form.save(commit=False)
            quiz.course = course
            quiz.save()
            messages.success(request, f'Quiz "{quiz.title}" created! Add your questions below.')
            return redirect('quizzes:add_question', quiz_pk=quiz.pk)
    else:
        form = QuizForm()

    return render(request, 'quizzes/quiz_form.html', {
        'form': form,
        'courses': courses,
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
                marks_int = max(1, int(q_marks))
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
@require_POST
def delete_question(request, question_pk):
    question = get_object_or_404(Question, pk=question_pk)
    quiz = question.quiz
    if not _is_quiz_instructor(request.user, quiz):
        messages.error(request, 'Access denied.')
        return redirect('quizzes:quiz_list')
    question.delete()
    messages.success(request, 'Question removed.')
    return redirect('quizzes:add_question', quiz_pk=quiz.pk)


@login_required
def take_quiz(request, pk):
    quiz = get_object_or_404(Quiz, pk=pk)

    is_instructor_or_staff = request.user.is_teacher() or _is_quiz_instructor(request.user, quiz)
    session_code = request.GET.get('session') or request.POST.get('session_code') or ''
    live_session = None
    if session_code:
        live_session = LiveQuizSession.objects.filter(
            session_code=session_code.strip().upper(),
            quiz=quiz,
            status=LiveQuizSession.STATUS_LIVE,
        ).first()
        if not live_session:
            messages.warning(request, 'That live quiz session has ended or is invalid.')
            return redirect('quizzes:join_live_quiz')

    if not is_instructor_or_staff and not live_session:
        if not Enrollment.objects.filter(student=request.user, course=quiz.course).exists():
            messages.error(request, 'You must be enrolled in this course to take the quiz.')
            return redirect('courses:course_detail', pk=quiz.course.pk)

    questions = quiz.questions.prefetch_related('choices').all()
    if not questions.exists():
        messages.warning(request, 'This quiz does not have any questions yet.')
        return redirect('quizzes:quiz_detail', pk=pk)

    # Reuse existing active uncompleted attempt for server-side timer persistence & autosave
    attempt = QuizAttempt.objects.filter(
        quiz=quiz,
        student=request.user,
        live_session=live_session,
        completed_at__isnull=True,
    ).order_by('-started_at').first()

    if attempt is None:
        attempt = QuizAttempt.objects.create(
            quiz=quiz,
            student=request.user,
            live_session=live_session,
            total_marks=sum(q.marks for q in questions),
        )

    remaining_seconds = attempt.remaining_seconds()

    if request.method == 'POST' or remaining_seconds <= 0:
        is_auto = (remaining_seconds <= 0) or (request.POST.get('auto_submitted') == '1')
        post_data = request.POST if request.method == 'POST' else None
        _finalize_attempt(attempt, questions, post_data=post_data, auto_submitted=is_auto)
        if is_auto:
            messages.info(request, 'Time expired — your answers were submitted automatically!')
        else:
            messages.success(request, 'Quiz submitted successfully!')
        return redirect('quizzes:quiz_result', pk=attempt.pk)

    # Restore any auto-saved choices from previous clicks/page reload
    saved_choice_ids = set(
        QuizAnswer.objects.filter(attempt=attempt).values_list('selected_choices__id', flat=True)
    )
    saved_choice_ids.discard(None)

    return render(request, 'quizzes/take_quiz.html', {
        'quiz': quiz,
        'questions': questions,
        'attempt': attempt,
        'live_session': live_session,
        'remaining_seconds': remaining_seconds,
        'saved_choice_ids': saved_choice_ids,
    })


@login_required
@require_POST
def autosave_quiz_answer(request, attempt_pk):
    """AJAX endpoint persisting student answers live mid-quiz."""
    attempt = get_object_or_404(QuizAttempt, pk=attempt_pk, student=request.user)
    if attempt.completed_at is not None:
        return JsonResponse({'ok': False, 'error': 'Attempt already submitted.'}, status=400)

    try:
        payload = json.loads(request.body.decode('utf-8'))
    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse({'ok': False, 'error': 'Invalid JSON payload.'}, status=400)

    question = get_object_or_404(Question, pk=payload.get('question_id'), quiz=attempt.quiz)
    choice_ids = payload.get('choice_ids', [])
    if not isinstance(choice_ids, list):
        choice_ids = [choice_ids]

    answer, _ = QuizAnswer.objects.get_or_create(attempt=attempt, question=question)
    if choice_ids:
        choices = Choice.objects.filter(pk__in=choice_ids, question=question)
        answer.selected_choices.set(choices)
    else:
        answer.selected_choices.clear()
    answer.save()

    answered_count = (
        QuizAnswer.objects.filter(attempt=attempt, selected_choices__isnull=False)
        .values('question_id').distinct().count()
    )

    return JsonResponse({
        'ok': True,
        'answered_count': answered_count,
        'remaining_seconds': attempt.remaining_seconds(),
    })


@login_required
@require_POST
def host_live_quiz(request, pk):
    """Teacher launches or re-opens a live classroom quiz session with a 6-char Join Code."""
    quiz = get_object_or_404(Quiz, pk=pk)
    if not _is_quiz_instructor(request.user, quiz):
        messages.error(request, 'Only the course instructor can host a live quiz.')
        return redirect('quizzes:quiz_detail', pk=pk)

    if not quiz.questions.exists():
        messages.warning(request, 'Add at least one question before launching a live quiz.')
        return redirect('quizzes:add_question', quiz_pk=pk)

    session = LiveQuizSession.objects.filter(
        quiz=quiz,
        host=request.user,
        status=LiveQuizSession.STATUS_LIVE,
    ).first()
    if session is None:
        session = LiveQuizSession.objects.create(quiz=quiz, host=request.user)
        messages.success(request, f'Live Quiz started! Share join code: {session.session_code}')
    else:
        messages.info(request, f'Resumed active live session: {session.session_code}')

    return redirect('quizzes:live_quiz_host', session_code=session.session_code)


@login_required
def live_quiz_host(request, session_code):
    """Real-time instructor monitor showing Join Code, live participants, scoreboard, and accuracy chart."""
    session = get_object_or_404(
        LiveQuizSession.objects.select_related('quiz', 'quiz__course', 'host'),
        session_code=session_code.upper(),
    )
    if not _is_quiz_instructor(request.user, session.quiz):
        messages.error(request, 'Only the instructor can view the live host monitor.')
        return redirect('quizzes:quiz_detail', pk=session.quiz.pk)

    return render(request, 'quizzes/live_host.html', {
        'session': session,
        'quiz': session.quiz,
        'join_url': request.build_absolute_uri(f"/quizzes/join/?code={session.session_code}"),
    })


@login_required
@require_POST
def end_live_quiz(request, session_code):
    """End an active live quiz session and auto-submit any in-progress attempts."""
    session = get_object_or_404(LiveQuizSession, session_code=session_code.upper())
    if not _is_quiz_instructor(request.user, session.quiz):
        messages.error(request, 'Access denied.')
        return redirect('quizzes:quiz_list')

    if session.status != LiveQuizSession.STATUS_ENDED:
        questions = session.quiz.questions.prefetch_related('choices').all()
        for pending in session.attempts.filter(completed_at__isnull=True):
            _finalize_attempt(pending, questions, post_data=None, auto_submitted=True)
        session.status = LiveQuizSession.STATUS_ENDED
        session.ended_at = timezone.now()
        session.save()
        messages.success(request, f'Live session {session.session_code} ended and all open attempts finalized.')

    return redirect('quizzes:live_quiz_host', session_code=session.session_code)


@login_required
def join_live_quiz(request):
    """Allow students to enter a 6-character Join Code (or click an active session) to take a live quiz."""
    prefill_code = request.GET.get('code', '').strip().upper()
    if request.method == 'POST':
        code = request.POST.get('session_code', '').strip().upper()
        session = LiveQuizSession.objects.filter(
            session_code=code,
            status=LiveQuizSession.STATUS_LIVE,
        ).select_related('quiz', 'quiz__course').first()

        if not session:
            messages.error(request, f'No active live quiz session found for code "{code}".')
            return redirect('quizzes:join_live_quiz')

        # Auto-enroll student so classroom/mentor live demo works frictionlessly
        if not request.user.is_teacher() and not request.user.is_staff:
            Enrollment.objects.get_or_create(student=request.user, course=session.quiz.course)

        return redirect(f"/quizzes/{session.quiz.pk}/take/?session={session.session_code}")

    active_sessions = LiveQuizSession.objects.filter(
        status=LiveQuizSession.STATUS_LIVE
    ).select_related('quiz', 'quiz__course', 'host')
    return render(request, 'quizzes/join_live.html', {
        'prefill_code': prefill_code,
        'active_sessions': active_sessions,
    })


@login_required
def api_live_session_status(request, session_code):
    """Real-time JSON API returning live session scoreboard, progress counts, and per-question accuracy."""
    session = get_object_or_404(
        LiveQuizSession.objects.select_related('quiz'),
        session_code=session_code.upper(),
    )
    attempts = list(
        session.attempts.select_related('student').order_by('-score', 'time_taken_seconds', 'started_at')
    )
    submitted = [a for a in attempts if a.completed_at is not None]
    in_progress = [a for a in attempts if a.completed_at is None]

    # Sort submitted first (by score desc, time asc), then in-progress
    submitted.sort(key=lambda a: (-float(a.score), a.time_taken_seconds or 999999))
    analytics = _compute_quiz_analytics(session.quiz, submitted)

    scoreboard = []
    for idx, a in enumerate(submitted, start=1):
        scoreboard.append({
            'rank': idx,
            'attempt_id': a.pk,
            'username': a.student.username,
            'full_name': a.student.get_full_name() or a.student.username,
            'status': 'Submitted',
            'score': float(a.score),
            'total_marks': a.total_marks,
            'percentage': a.percentage(),
            'passed': a.passed(),
            'time_taken': a.duration_display(),
            'auto_submitted': a.auto_submitted,
        })
    for a in in_progress:
        answered = QuizAnswer.objects.filter(attempt=a, selected_choices__isnull=False).values('question_id').distinct().count()
        scoreboard.append({
            'rank': None,
            'attempt_id': a.pk,
            'username': a.student.username,
            'full_name': a.student.get_full_name() or a.student.username,
            'status': f'In Progress ({answered}/{session.quiz.questions.count()})',
            'score': 0,
            'total_marks': a.total_marks,
            'percentage': 0,
            'passed': False,
            'time_taken': f"{max(0, int((timezone.now() - a.started_at).total_seconds()))}s",
            'auto_submitted': False,
        })

    return JsonResponse({
        'session_code': session.session_code,
        'status': session.status,
        'quiz_title': session.quiz.title,
        'joined_count': len(attempts),
        'submitted_count': len(submitted),
        'in_progress_count': len(in_progress),
        'avg_pct': analytics['avg_score'],
        'pass_rate': analytics['pass_rate'],
        'passed_count': analytics['passed_count'],
        'scoreboard': scoreboard,
        'question_stats': analytics['question_stats'],
    })


@login_required
def quiz_result(request, pk):
    attempt = get_object_or_404(QuizAttempt.objects.select_related('quiz', 'quiz__course', 'live_session'), pk=pk)
    if attempt.student != request.user and not request.user.is_teacher() and not request.user.is_staff:
        messages.error(request, 'You do not have permission to view this quiz result.')
        return redirect('quizzes:quiz_list')

    answers = attempt.answers.select_related('question').prefetch_related('selected_choices', 'question__choices')
    correct_count = sum(1 for a in answers if a.is_correct)

    # Calculate student rank among completed attempts for this quiz
    better_or_faster = 0
    same_quiz_attempts = QuizAttempt.objects.filter(quiz=attempt.quiz, completed_at__isnull=False)
    for other in same_quiz_attempts:
        if other.pk == attempt.pk:
            continue
        if (other.score > attempt.score) or (
            other.score == attempt.score and (other.time_taken_seconds or 0) < (attempt.time_taken_seconds or 0)
        ):
            better_or_faster += 1

    return render(request, 'quizzes/quiz_result.html', {
        'attempt': attempt,
        'quiz': attempt.quiz,
        'answers': answers,
        'correct_count': correct_count,
        'total_questions': len(answers),
        'percentage': attempt.percentage(),
        'passed': attempt.passed(),
        'rank': better_or_faster + 1,
        'total_participants': same_quiz_attempts.count(),
    })


@login_required
def quiz_results_teacher(request, pk):
    quiz = get_object_or_404(Quiz, pk=pk)
    if not _is_quiz_instructor(request.user, quiz):
        messages.error(request, 'Access denied.')
        return redirect('quizzes:quiz_list')

    attempts = (
        QuizAttempt.objects
        .filter(quiz=quiz, completed_at__isnull=False)
        .select_related('student', 'live_session')
        .order_by('-score', 'time_taken_seconds', '-completed_at')
    )
    analytics = _compute_quiz_analytics(quiz, attempts)

    return render(request, 'quizzes/quiz_results_teacher.html', {
        'quiz': quiz,
        'attempts': attempts,
        'avg_score': analytics['avg_score'],
        'passed_count': analytics['passed_count'],
        'pass_rate': analytics['pass_rate'],
        'highest_score': analytics['highest_score'],
        'avg_time_display': analytics['avg_time_display'],
        'question_stats': analytics['question_stats'],
        'question_stats_json': json.dumps(analytics['question_stats']),
    })


@login_required
def export_quiz_results_csv(request, pk):
    """Export all completed attempts for a quiz as a downloadable CSV gradebook."""
    quiz = get_object_or_404(Quiz, pk=pk)
    if not _is_quiz_instructor(request.user, quiz):
        messages.error(request, 'Access denied.')
        return redirect('quizzes:quiz_list')

    attempts = (
        QuizAttempt.objects
        .filter(quiz=quiz, completed_at__isnull=False)
        .select_related('student', 'live_session')
        .order_by('-score', 'time_taken_seconds')
    )

    filename = f"{slugify(quiz.title) or 'quiz'}_results.csv"
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="{filename}"'

    writer = csv.writer(response)
    writer.writerow([
        'Rank', 'Student Name', 'Username', 'Email',
        'Score', 'Total Marks', 'Percentage (%)', 'Result',
        'Time Taken', 'Auto Submitted', 'Live Session Code', 'Completed At'
    ])
    for idx, attempt in enumerate(attempts, start=1):
        writer.writerow([
            idx,
            attempt.student.get_full_name() or attempt.student.username,
            attempt.student.username,
            attempt.student.email,
            attempt.score,
            attempt.total_marks,
            attempt.percentage(),
            'Passed' if attempt.passed() else 'Failed',
            attempt.duration_display(),
            'Yes' if attempt.auto_submitted else 'No',
            attempt.live_session.session_code if attempt.live_session else 'Standard',
            attempt.completed_at.strftime('%Y-%m-%d %H:%M:%S') if attempt.completed_at else '',
        ])
    return response


@login_required
def leaderboard(request):
    """Global quiz leaderboard ranked by total cumulative score and accuracy."""
    student_stats = (
        QuizAttempt.objects
        .filter(completed_at__isnull=False)
        .values('student__id', 'student__username', 'student__first_name', 'student__last_name')
        .annotate(
            total_score=Sum('score'),
            total_marks=Sum('total_marks'),
            attempts=Count('id'),
        )
        .order_by('-total_score', '-attempts')
    )

    board = []
    for s in student_stats:
        total_m = s['total_marks'] or 0
        total_s = s['total_score'] or 0
        pct = round((float(total_s) / total_m * 100), 1) if total_m > 0 else 0
        passes = sum(
            1 for a in QuizAttempt.objects.filter(
                student_id=s['student__id'],
                completed_at__isnull=False
            ).select_related('quiz') if a.passed()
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
