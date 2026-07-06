from django.urls import path
from . import views

urlpatterns = [
    path('courses', views.index, name='courses'),
    path('courses/', views.index, name='courses_with_slash'),
]
