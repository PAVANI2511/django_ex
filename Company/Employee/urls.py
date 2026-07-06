from django.urls import path
from . import views

urlpatterns = [
    path('employee', views.index, name='employee'),
    path('employee/', views.index, name='employee_with_slash'),
]
