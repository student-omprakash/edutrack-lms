from django.test import TestCase, Client
from django.urls import reverse
from accounts.models import User
from courses.models import Course, Lesson, Enrollment, LessonProgress
from assignments.models import Assignment, Submission
from quizzes.models import Quiz, Question, Choice, QuizAttempt
from django.utils import timezone
from datetime import timedelta

class SmartLMSTests(TestCase):
    def setUp(self):
        self.client = Client()
        # Teacher
        self.teacher = User.objects.create_user(
            username='test_teacher',
            password='password123',
            role=User.TEACHER,
            email='teacher@test.com'
        )
        # Student
        self.student = User.objects.create_user(
            username='test_student',
            password='password123',
            role=User.STUDENT,
            email='student@test.com'
        )
        # Course
        self.course = Course.objects.create(
            title='Django Masterclass',
            description='Test course description',
            teacher=self.teacher
        )
        # Lesson
        self.lesson = Lesson.objects.create(
            course=self.course,
            title='Lesson 1: Intro',
            content='Lesson content',
            order=1
        )
        # Assignment
        self.assignment = Assignment.objects.create(
            course=self.course,
            title='Assignment 1',
            description='Do this assignment',
            due_date=timezone.now() + timedelta(days=5),
            max_marks=100
        )
        # Quiz
        self.quiz = Quiz.objects.create(
            course=self.course,
            title='Quiz 1',
            description='Test quiz',
            time_limit=10,
            pass_mark=50
        )
        self.question = Question.objects.create(
            quiz=self.quiz,
            text='What is 2+2?',
            marks=1,
            question_type=Question.SINGLE
        )
        self.choice1 = Choice.objects.create(question=self.question, text='4', is_correct=True)
        self.choice2 = Choice.objects.create(question=self.question, text='5', is_correct=False)

    def test_homepage(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Smart')

    def test_course_list(self):
        response = self.client.get(reverse('courses:course_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Django Masterclass')

    def test_course_detail(self):
        response = self.client.get(reverse('courses:course_detail', args=[self.course.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Lesson 1: Intro')

    def test_student_enrollment(self):
        self.client.login(username='test_student', password='password123')
        response = self.client.post(reverse('courses:enroll', args=[self.course.pk]), follow=True)
        self.assertEqual(response.status_code, 200)
        self.assertTrue(Enrollment.objects.filter(student=self.student, course=self.course).exists())

    def test_student_dashboard(self):
        self.client.login(username='test_student', password='password123')
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Student Portal')

    def test_teacher_dashboard(self):
        self.client.login(username='test_teacher', password='password123')
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Teacher Portal')

    def test_assignment_submission_and_grading(self):
        # Enroll first
        Enrollment.objects.create(student=self.student, course=self.course)
        self.client.login(username='test_student', password='password123')
        
        # Submit assignment
        sub_resp = self.client.post(reverse('assignments:submit_assignment', args=[self.assignment.pk]), {
            'text_answer': 'My completed submission answer'
        }, follow=True)
        self.assertEqual(sub_resp.status_code, 200)
        sub = Submission.objects.get(student=self.student, assignment=self.assignment)
        self.assertEqual(sub.text_answer, 'My completed submission answer')

        # Teacher grades assignment
        self.client.login(username='test_teacher', password='password123')
        grade_resp = self.client.post(reverse('assignments:grade_submission', args=[sub.pk]), {
            'grade': 95,
            'feedback': 'Great work!'
        }, follow=True)
        self.assertEqual(grade_resp.status_code, 200)
        sub.refresh_from_db()
        self.assertEqual(sub.grade, 95)
        self.assertEqual(sub.feedback, 'Great work!')

    def test_quiz_flow(self):
        # Enroll student
        Enrollment.objects.create(student=self.student, course=self.course)
        self.client.login(username='test_student', password='password123')
        
        # Take quiz
        response = self.client.post(reverse('quizzes:take_quiz', args=[self.quiz.pk]), {
            f'choice_{self.question.pk}': [self.choice1.pk]
        }, follow=True)
        self.assertEqual(response.status_code, 200)
        attempt = QuizAttempt.objects.get(student=self.student, quiz=self.quiz)
        self.assertEqual(attempt.score, 1)
        self.assertTrue(attempt.passed())
