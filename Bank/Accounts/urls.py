from django.urls import path
from . import views

urlpatterns = [
    path('accounts', views.index, name='accounts'),
    path('accounts/', views.index, name='accounts_with_slash'),
]
