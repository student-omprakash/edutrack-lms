import json
from datetime import timedelta
from django.test import TestCase, Client
from django.urls import reverse
from django.utils import timezone
from accounts.models import User
from courses.models import Course, Lesson, Enrollment, LessonProgress
from quizzes.models import Quiz, Question, Choice, QuizAttempt, QuizAnswer, LiveQuizSession


class LiveQuizAndBackendFeatureTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.teacher = User.objects.create_user(
            username='prof_django',
            password='password123',
            role=User.TEACHER,
            email='prof@edutrack.local',
            first_name='Prof',
            last_name='Django',
        )
        self.student = User.objects.create_user(
            username='student_one',
            password='password123',
            role=User.STUDENT,
            email='s1@edutrack.local',
            first_name='Alice',
            last_name='Dev',
        )
        self.other_student = User.objects.create_user(
            username='student_two',
            password='password123',
            role=User.STUDENT,
            email='s2@edutrack.local',
            first_name='Bob',
            last_name='Ops',
        )
        self.course = Course.objects.create(
            title='Backend Django Systems',
            description='ORM, Views, REST APIs & Live Quizzes',
            teacher=self.teacher,
        )
        self.lesson = Lesson.objects.create(
            course=self.course,
            title='Django ORM Deep Dive',
            content='QuerySets and transactions',
            order=1,
        )
        self.quiz = Quiz.objects.create(
            course=self.course,
            title='Django Live Assessment',
            description='Live backend check',
            time_limit=10,
            pass_mark=50,
        )
        self.q1 = Question.objects.create(
            quiz=self.quiz,
            text='Which decorator wraps database calls atomically?',
            question_type=Question.SINGLE,
            marks=5,
            order=1,
        )
        self.q1_correct = Choice.objects.create(question=self.q1, text='transaction.atomic', is_correct=True)
        self.q1_wrong = Choice.objects.create(question=self.q1, text='cache.page', is_correct=False)

        self.q2 = Question.objects.create(
            quiz=self.quiz,
            text='Which HTTP status means Created?',
            question_type=Question.SINGLE,
            marks=5,
            order=2,
        )
        self.q2_correct = Choice.objects.create(question=self.q2, text='201', is_correct=True)
        self.q2_wrong = Choice.objects.create(question=self.q2, text='404', is_correct=False)

    def test_live_quiz_host_join_autosave_submit_and_api_status(self):
        # 1. Teacher launches live quiz session
        self.client.login(username='prof_django', password='password123')
        resp = self.client.post(reverse('quizzes:host_live_quiz', args=[self.quiz.pk]), follow=True)
        self.assertEqual(resp.status_code, 200)
        session = LiveQuizSession.objects.get(quiz=self.quiz, status=LiveQuizSession.STATUS_LIVE)
        self.assertEqual(len(session.session_code), 6)

        # 2. Student joins by session code (also auto-enrolls into course)
        self.client.login(username='student_one', password='password123')
        join_resp = self.client.post(
            reverse('quizzes:join_live_quiz'),
            {'session_code': session.session_code},
            follow=True,
        )
        self.assertEqual(join_resp.status_code, 200)
        self.assertTrue(Enrollment.objects.filter(student=self.student, course=self.course).exists())
        attempt = QuizAttempt.objects.get(quiz=self.quiz, student=self.student, live_session=session)
        self.assertIsNone(attempt.completed_at)

        # 3. Student autosaves an answer via AJAX JSON endpoint
        autosave_resp = self.client.post(
            reverse('quizzes:autosave_answer', args=[attempt.pk]),
            data=json.dumps({'question_id': self.q1.pk, 'choice_ids': [self.q1_correct.pk]}),
            content_type='application/json',
        )
        self.assertEqual(autosave_resp.status_code, 200)
        self.assertTrue(autosave_resp.json()['ok'])
        self.assertEqual(autosave_resp.json()['answered_count'], 1)

        # 4. Student submits full quiz
        submit_resp = self.client.post(
            f"{reverse('quizzes:take_quiz', args=[self.quiz.pk])}?session={session.session_code}",
            {
                f'question_{self.q1.pk}': [str(self.q1_correct.pk)],
                f'question_{self.q2.pk}': [str(self.q2_correct.pk)],
                'session_code': session.session_code,
            },
            follow=True,
        )
        self.assertEqual(submit_resp.status_code, 200)
        attempt.refresh_from_db()
        self.assertIsNotNone(attempt.completed_at)
        self.assertEqual(float(attempt.score), 10.0)
        self.assertEqual(attempt.percentage(), 100.0)
        self.assertTrue(attempt.passed())

        # 5. Live polling API returns updated scoreboard & per-question accuracy
        self.client.login(username='prof_django', password='password123')
        status_resp = self.client.get(reverse('quizzes:api_live_status', args=[session.session_code]))
        self.assertEqual(status_resp.status_code, 200)
        payload = status_resp.json()
        self.assertEqual(payload['submitted_count'], 1)
        self.assertEqual(payload['passed_count'], 1)
        self.assertEqual(payload['scoreboard'][0]['username'], 'student_one')
        self.assertEqual(payload['question_stats'][0]['accuracy'], 100.0)

    def test_server_side_timeout_auto_submits_saved_answers(self):
        Enrollment.objects.create(student=self.student, course=self.course)
        attempt = QuizAttempt.objects.create(quiz=self.quiz, student=self.student, total_marks=10)
        # Backdate started_at past 10-minute time_limit
        QuizAttempt.objects.filter(pk=attempt.pk).update(started_at=timezone.now() - timedelta(minutes=15))
        ans = QuizAnswer.objects.create(attempt=attempt, question=self.q1)
        ans.selected_choices.add(self.q1_correct)

        self.client.login(username='student_one', password='password123')
        resp = self.client.get(reverse('quizzes:take_quiz', args=[self.quiz.pk]), follow=True)
        self.assertEqual(resp.status_code, 200)
        attempt.refresh_from_db()
        self.assertIsNotNone(attempt.completed_at)
        self.assertTrue(attempt.auto_submitted)
        self.assertEqual(float(attempt.score), 5.0)

    def test_end_live_session_finalizes_open_attempts_and_csv_export(self):
        self.client.login(username='prof_django', password='password123')
        session = LiveQuizSession.objects.create(quiz=self.quiz, host=self.teacher)
        open_attempt = QuizAttempt.objects.create(
            quiz=self.quiz, student=self.other_student, live_session=session, total_marks=10
        )
        ans = QuizAnswer.objects.create(attempt=open_attempt, question=self.q2)
        ans.selected_choices.add(self.q2_correct)

        end_resp = self.client.post(reverse('quizzes:end_live_quiz', args=[session.session_code]), follow=True)
        self.assertEqual(end_resp.status_code, 200)
        session.refresh_from_db()
        open_attempt.refresh_from_db()
        self.assertEqual(session.status, LiveQuizSession.STATUS_ENDED)
        self.assertIsNotNone(open_attempt.completed_at)
        self.assertTrue(open_attempt.auto_submitted)
        self.assertEqual(float(open_attempt.score), 5.0)

        # CSV export
        csv_resp = self.client.get(reverse('quizzes:export_quiz_results_csv', args=[self.quiz.pk]))
        self.assertEqual(csv_resp.status_code, 200)
        self.assertEqual(csv_resp['Content-Type'], 'text/csv')
        self.assertIn('student_two', csv_resp.content.decode('utf-8'))

    def test_health_api_and_course_certificate(self):
        health_resp = self.client.get(reverse('api_health'))
        self.assertEqual(health_resp.status_code, 200)
        data = health_resp.json()
        self.assertEqual(data['status'], 'healthy')
        self.assertEqual(data['database'], 'connected')
        self.assertIn('quizzes', data['metrics'])

        Enrollment.objects.create(student=self.student, course=self.course)
        LessonProgress.objects.create(student=self.student, lesson=self.lesson, completed=True)
        self.client.login(username='student_one', password='password123')
        cert_resp = self.client.get(reverse('courses:course_certificate', args=[self.course.pk]))
        self.assertEqual(cert_resp.status_code, 200)
        self.assertContains(cert_resp, 'Certificate of Completion')
        self.assertContains(cert_resp, f'EDU-{self.course.pk:03d}-{self.student.pk:04d}')
