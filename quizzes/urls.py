from django.urls import path
from . import views

app_name = 'quizzes'

urlpatterns = [
    path('', views.quiz_list, name='quiz_list'),
    path('leaderboard/', views.leaderboard, name='leaderboard'),
    path('<int:pk>/', views.quiz_detail, name='quiz_detail'),
    path('course/<int:course_pk>/create/', views.create_quiz, name='create_quiz'),
    path('create/<int:course_pk>/', views.create_quiz, name='quiz_create'),
    path('<int:quiz_pk>/add-question/', views.add_question, name='add_question'),
    path('<int:pk>/take/', views.take_quiz, name='take_quiz'),
    path('result/<int:pk>/', views.quiz_result, name='quiz_result'),
    path('<int:pk>/results/', views.quiz_results_teacher, name='quiz_results_teacher'),
]
