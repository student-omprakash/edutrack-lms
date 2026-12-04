from django.urls import path
from . import views

app_name = 'quizzes'

urlpatterns = [
    path('', views.quiz_list, name='quiz_list'),
    path('create/', views.create_quiz_hub, name='create_quiz_hub'),
    path('join/', views.join_live_quiz, name='join_live_quiz'),
    path('leaderboard/', views.leaderboard, name='leaderboard'),
    path('<int:pk>/', views.quiz_detail, name='quiz_detail'),
    path('course/<int:course_pk>/create/', views.create_quiz, name='create_quiz'),
    path('create/<int:course_pk>/', views.create_quiz, name='quiz_create'),
    path('<int:quiz_pk>/add-question/', views.add_question, name='add_question'),
    path('question/<int:question_pk>/delete/', views.delete_question, name='delete_question'),
    path('<int:pk>/take/', views.take_quiz, name='take_quiz'),
    path('attempt/<int:attempt_pk>/autosave/', views.autosave_quiz_answer, name='autosave_answer'),
    path('result/<int:pk>/', views.quiz_result, name='quiz_result'),
    path('<int:pk>/results/', views.quiz_results_teacher, name='quiz_results_teacher'),
    path('<int:pk>/results/export/', views.export_quiz_results_csv, name='export_quiz_results_csv'),
    path('<int:pk>/host-live/', views.host_live_quiz, name='host_live_quiz'),
    path('live/<str:session_code>/host/', views.live_quiz_host, name='live_quiz_host'),
    path('live/<str:session_code>/end/', views.end_live_quiz, name='end_live_quiz'),
    path('api/live/<str:session_code>/status/', views.api_live_session_status, name='api_live_status'),
]
