# projects/urls.py
from django.urls import path
from . import views

app_name = 'projects'

urlpatterns = [
    # Lista de projetos
    path('', views.ProjectListView.as_view(), name='list'),
    
    # Detalhes de um projeto
    path('<int:pk>/', views.ProjectDetailView.as_view(), name='detail'),
    
    # (Opcional) Projetos por categoria
    path('categoria/<str:category>/', views.ProjectListView.as_view(), name='by_category'),
]
