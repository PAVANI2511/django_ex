from django.urls import path
from . import views

urlpatterns = [
    path('teachers', views.index, name='teachers'),
    path('teachers/', views.index, name='teachers_with_slash'),
]
