from django.urls import path
from . import views

urlpatterns = [
    path('patient', views.index, name='patient'),
    path('patient/', views.index, name='patient_with_slash'),
]
