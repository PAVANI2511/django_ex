from django.urls import path
from . import views

urlpatterns = [
    path('department', views.index, name='department'),
    path('department/', views.index, name='department_with_slash'),
]
