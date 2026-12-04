import secrets
from django.db import models
from django.conf import settings
from django.utils import timezone
from courses.models import Course


def generate_session_code():
    """Generate a readable 6-character uppercase room code for live quizzes."""
    alphabet = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'
    return ''.join(secrets.choice(alphabet) for _ in range(6))


class Quiz(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='quizzes')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    time_limit = models.PositiveIntegerField(default=30, help_text='Time limit in minutes')
    pass_mark = models.PositiveIntegerField(default=60, help_text='Passing percentage')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    def total_marks(self):
        return sum(q.marks for q in self.questions.all())


class LiveQuizSession(models.Model):
    STATUS_LIVE = 'live'
    STATUS_ENDED = 'ended'
    STATUS_CHOICES = [
        (STATUS_LIVE, 'Live'),
        (STATUS_ENDED, 'Ended'),
    ]

    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name='live_sessions')
    host = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='hosted_live_quizzes',
    )
    session_code = models.CharField(max_length=8, unique=True, default=generate_session_code)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default=STATUS_LIVE)
    started_at = models.DateTimeField(auto_now_add=True)
    ended_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-started_at']

    def __str__(self):
        return f"{self.quiz.title} [{self.session_code}]"

    def save(self, *args, **kwargs):
        if not self.session_code:
            code = generate_session_code()
            while LiveQuizSession.objects.filter(session_code=code).exists():
                code = generate_session_code()
            self.session_code = code
        super().save(*args, **kwargs)


class Question(models.Model):
    SINGLE = 'single'
    MULTIPLE = 'multiple'
    TYPE_CHOICES = [(SINGLE, 'Single Answer'), (MULTIPLE, 'Multiple Answers')]
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name='questions')
    text = models.TextField()
    question_type = models.CharField(max_length=10, choices=TYPE_CHOICES, default=SINGLE)
    marks = models.PositiveIntegerField(default=1)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"Q{self.order}: {self.text[:50]}"


class Choice(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='choices')
    text = models.CharField(max_length=500)
    is_correct = models.BooleanField(default=False)

    def __str__(self):
        return self.text


class QuizAttempt(models.Model):
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name='attempts')
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='quiz_attempts'
    )
    live_session = models.ForeignKey(
        LiveQuizSession,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='attempts',
    )
    score = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    total_marks = models.PositiveIntegerField(default=0)
    time_taken_seconds = models.PositiveIntegerField(default=0)
    auto_submitted = models.BooleanField(default=False)
    started_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    def percentage(self):
        if self.total_marks == 0:
            return 0
        return round((float(self.score) / self.total_marks) * 100, 2)

    def passed(self):
        return self.percentage() >= self.quiz.pass_mark

    def remaining_seconds(self):
        """Return server-computed remaining seconds before the quiz timer expires."""
        if self.completed_at is not None:
            return 0
        total_seconds = self.quiz.time_limit * 60
        elapsed = (timezone.now() - self.started_at).total_seconds()
        return max(0, int(total_seconds - elapsed))

    def duration_display(self):
        """Format completion duration cleanly as e.g. '2m 15s' or '42s'."""
        secs = self.time_taken_seconds or 0
        mins, rem = divmod(secs, 60)
        return f"{mins}m {rem}s" if mins else f"{rem}s"


class QuizAnswer(models.Model):
    attempt = models.ForeignKey(QuizAttempt, on_delete=models.CASCADE, related_name='answers')
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    selected_choices = models.ManyToManyField(Choice, blank=True)
    is_correct = models.BooleanField(default=False)
