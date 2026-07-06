from django.urls import path
from . import views

urlpatterns = [
    path('doctor', views.index, name='doctor'),
    path('doctor/', views.index, name='doctor_with_slash'),
]
