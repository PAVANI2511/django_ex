from django.urls import path
from . import views

urlpatterns = [
    path('products', views.index, name='products'),
    path('products/', views.index, name='products_with_slash'),
]
