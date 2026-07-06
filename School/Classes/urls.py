from django.urls import path
from . import views

urlpatterns = [
    path('classes', views.index, name='classes'),
    path('classes/', views.index, name='classes_with_slash'),
]
