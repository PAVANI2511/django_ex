from django.urls import path
from . import views

urlpatterns = [
    path('loans', views.index, name='loans'),
    path('loans/', views.index, name='loans_with_slash'),
]
