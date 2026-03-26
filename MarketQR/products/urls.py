from django.urls import path
from . import views

urlpatterns = [
    path('qr/<int:product_id>/', views.product_qr, name='product_qr'),
]