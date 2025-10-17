# urls.py
from django.urls import path
from .views import create_order, payment_webhook

urlpatterns = [
    path('orders/', create_order, name='create-order'),
    path('orders/webhook/', payment_webhook, name='payment-webhook'),
]
