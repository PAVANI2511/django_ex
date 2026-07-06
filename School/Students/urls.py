from django.urls import path
from . import views

urlpatterns = [
    path('students', views.index, name='students'),
    path('students/', views.index, name='students_with_slash'),
]
