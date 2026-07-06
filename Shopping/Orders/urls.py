from django.urls import path
from . import views

urlpatterns = [
    path('orders', views.index, name='orders'),
    path('orders/', views.index, name='orders_with_slash'),
]
