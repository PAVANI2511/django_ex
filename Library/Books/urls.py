from django.urls import path
from . import views

urlpatterns = [
    path('books', views.index, name='books'),
    path('books/', views.index, name='books_with_slash'),
]
