from django.urls import path
from . import views

app_name = 'hostels'

urlpatterns = [
    path('', views.hostel_list, name='hostel_list'),
    path('apply/', views.apply_hostel, name='apply_hostel'),
    path('apply/<int:room_pk>/', views.apply_hostel, name='apply_room'),
    path('my-hostel/', views.my_hostel, name='my_hostel'),
    path('manage/', views.manage_allocations, name='manage_allocations'),
    path('manage/<int:pk>/<str:action>/', views.update_allocation_status, name='update_status'),
    path('api/allocation/<int:pk>/<str:action>/', views.api_update_allocation_status, name='api_update_status'),
]
