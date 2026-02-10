# Certificados/urls.py
from django.urls import path
from . import views

app_name = 'certificados'

urlpatterns = [
    # Lista de certificados por roadmap
    path('', views.CertificadoListView.as_view(), name='list'),
    
    # Detalhe de um roadmap
    path('roadmap/<int:pk>/', views.RoadmapDetailView.as_view(), name='roadmap_detail'),
    
    # Thumbnail gerado a partir do PDF (primeira página)
    path('thumbnail/<int:pk>.png', views.pdf_thumbnail, name='pdf_thumbnail'),
    
    # Detalhe de um certificado
    path('<int:pk>/', views.CertificadoDetailView.as_view(), name='detail'),
]
