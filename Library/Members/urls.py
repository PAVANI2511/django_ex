from django.urls import path
from . import views

urlpatterns = [
    path('members', views.index, name='members'),
    path('members/', views.index, name='members_with_slash'),
]
