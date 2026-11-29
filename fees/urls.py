from django.urls import path
from . import views

app_name = 'fees'

urlpatterns = [
    path('', views.fee_dashboard, name='fee_dashboard'),
    path('pay/<int:invoice_pk>/', views.pay_fee, name='pay_fee'),
    path('api/quick-pay/<int:invoice_pk>/', views.api_quick_pay, name='api_quick_pay'),
    path('receipt/<int:payment_pk>/', views.fee_receipt, name='fee_receipt'),
    path('create-invoice/', views.create_invoice, name='create_invoice'),
]
