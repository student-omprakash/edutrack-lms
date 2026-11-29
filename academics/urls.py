from django.urls import path
from . import views

app_name = 'academics'

urlpatterns = [
    path('', views.academics_overview, name='overview'),
    path('timetable/', views.timetable_view, name='timetable'),
    path('attendance/', views.attendance_report, name='attendance_report'),
    path('attendance/<int:course_pk>/mark/', views.mark_attendance, name='mark_attendance'),
    path('api/attendance/mark-single/', views.api_mark_single_attendance, name='api_mark_single'),
    path('announcements/', views.announcements_list, name='announcements_list'),
]
