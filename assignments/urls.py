from django.urls import path
from . import views

app_name = 'assignments'

urlpatterns = [
    path('', views.assignment_list, name='assignment_list'),
    path('<int:pk>/', views.assignment_detail, name='assignment_detail'),
    path('course/<int:course_pk>/create/', views.create_assignment, name='assignment_create'),
    path('create/<int:course_pk>/', views.create_assignment, name='create_assignment'),
    path('<int:pk>/edit/', views.edit_assignment, name='edit_assignment'),
    path('<int:pk>/submit/', views.submit_assignment, name='submit_assignment'),
    path('submission/<int:pk>/grade/', views.grade_submission, name='grade_submission'),
]
