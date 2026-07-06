from django.urls import path
from . import views

urlpatterns = [
    path('menu', views.index, name='menu'),
    path('menu/', views.index, name='menu_with_slash'),
]
