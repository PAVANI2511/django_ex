from django.urls import path
from . import views

urlpatterns = [
    path('trainers', views.index, name='trainers'),
    path('trainers/', views.index, name='trainers_with_slash'),
]
