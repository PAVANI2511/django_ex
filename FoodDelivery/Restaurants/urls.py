from django.urls import path
from . import views

urlpatterns = [
    path('restaurants', views.index, name='restaurants'),
    path('restaurants/', views.index, name='restaurants_with_slash'),
]
