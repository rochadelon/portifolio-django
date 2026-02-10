# core/urls.py
from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    # Página inicial
    path('', views.IndexView.as_view(), name='index'),
    
    # Página sobre
    path('sobre/', views.AboutView.as_view(), name='about'),
]
