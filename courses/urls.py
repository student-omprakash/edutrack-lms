from django.urls import path
from . import views

app_name = 'courses'

urlpatterns = [
    path('', views.course_list, name='course_list'),
    path('<int:pk>/', views.course_detail, name='course_detail'),
    path('create/', views.create_course, name='create_course'),
    path('course-create/', views.create_course, name='course_create'),
    path('<int:pk>/edit/', views.edit_course, name='edit_course'),
    path('<int:pk>/course-edit/', views.edit_course, name='course_edit'),
    path('<int:pk>/delete/', views.delete_course, name='delete_course'),
    path('<int:pk>/enroll/', views.enroll_course, name='enroll'),
    path('<int:course_pk>/add-lesson/', views.add_lesson, name='add_lesson'),
    path('lesson/<int:lesson_pk>/complete/', views.mark_lesson_complete, name='mark_complete'),
    path('<int:pk>/certificate/', views.course_certificate, name='course_certificate'),
    path('my-courses/', views.my_courses, name='my_courses'),

    # Async APIs
    path('api/enroll/<int:pk>/', views.api_enroll_toggle, name='api_enroll'),
    path('api/lesson/<int:lesson_pk>/toggle/', views.api_toggle_lesson, name='api_toggle_lesson'),
    path('api/search/', views.api_search_courses, name='api_search'),
]
