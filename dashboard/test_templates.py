from django.test import TestCase, Client
from django.urls import reverse
from accounts.models import User
from courses.models import Course, Lesson, Enrollment
from assignments.models import Assignment, Submission
from quizzes.models import Quiz, Question, Choice, QuizAttempt

class TemplateRenderTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.teacher = User.objects.create_user(username='t1', password='p', role=User.TEACHER)
        self.student = User.objects.create_user(username='s1', password='p', role=User.STUDENT)
        self.course = Course.objects.create(title='C1', description='Desc', teacher=self.teacher)
        self.lesson = Lesson.objects.create(course=self.course, title='L1', content='Cnt', order=1)
        self.assignment = Assignment.objects.create(
            course=self.course, title='A1', description='D',
            due_date='2026-12-31 23:59:59+00:00', max_marks=100
        )
        self.quiz = Quiz.objects.create(course=self.course, title='Q1', time_limit=10, pass_mark=50)
        self.question = Question.objects.create(quiz=self.quiz, text='Q?', marks=1)
        self.choice = Choice.objects.create(question=self.question, text='Ans', is_correct=True)

    def test_all_pages_render(self):
        # Public
        self.assertEqual(self.client.get(reverse('home')).status_code, 200)
        self.assertEqual(self.client.get(reverse('accounts:login')).status_code, 200)
        self.assertEqual(self.client.get(reverse('accounts:register')).status_code, 200)
        self.assertEqual(self.client.get(reverse('courses:course_list')).status_code, 200)
        self.assertEqual(self.client.get(reverse('courses:course_detail', args=[self.course.pk])).status_code, 200)

        # Student Logged In
        self.client.login(username='s1', password='p')
        self.assertEqual(self.client.get(reverse('dashboard')).status_code, 200)
        self.assertEqual(self.client.get(reverse('accounts:profile')).status_code, 200)
        self.assertEqual(self.client.get(reverse('assignments:assignment_list')).status_code, 200)
        self.assertEqual(self.client.get(reverse('assignments:assignment_detail', args=[self.assignment.pk])).status_code, 200)
        self.assertEqual(self.client.get(reverse('quizzes:quiz_list')).status_code, 200)
        self.assertEqual(self.client.get(reverse('quizzes:quiz_detail', args=[self.quiz.pk])).status_code, 200)
        self.assertEqual(self.client.get(reverse('courses:my_courses')).status_code, 200)

        # Teacher Logged In
        self.client.login(username='t1', password='p')
        self.assertEqual(self.client.get(reverse('dashboard')).status_code, 200)
        self.assertEqual(self.client.get(reverse('courses:create_course')).status_code, 200)
        self.assertEqual(self.client.get(reverse('courses:edit_course', args=[self.course.pk])).status_code, 200)
        self.assertEqual(self.client.get(reverse('courses:add_lesson', args=[self.course.pk])).status_code, 200)
        self.assertEqual(self.client.get(reverse('assignments:create_assignment', args=[self.course.pk])).status_code, 200)
        self.assertEqual(self.client.get(reverse('quizzes:create_quiz', args=[self.course.pk])).status_code, 200)
        self.assertEqual(self.client.get(reverse('quizzes:add_question', args=[self.quiz.pk])).status_code, 200)
        self.assertEqual(self.client.get(reverse('quizzes:quiz_results_teacher', args=[self.quiz.pk])).status_code, 200)

    def test_new_features_render(self):
        """Test leaderboard, report card, and announcements pages."""
        # Student
        self.client.login(username='s1', password='p')
        self.assertEqual(self.client.get(reverse('quizzes:leaderboard')).status_code, 200)
        self.assertEqual(self.client.get(reverse('accounts:report_card')).status_code, 200)
        self.assertEqual(self.client.get(reverse('academics:announcements_list')).status_code, 200)

        # Teacher
        self.client.login(username='t1', password='p')
        self.assertEqual(self.client.get(reverse('quizzes:leaderboard')).status_code, 200)
        self.assertEqual(self.client.get(reverse('accounts:report_card_student', args=[self.student.pk])).status_code, 200)
