from django.urls import path
from . import views

urlpatterns = [
    path('transactions', views.index, name='transactions'),
    path('transactions/', views.index, name='transactions_with_slash'),
]
