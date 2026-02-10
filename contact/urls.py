# contact/urls.py
from django.urls import path
from . import views

app_name = 'contact'

urlpatterns = [
    # Formulário de contato
    path('', views.ContactFormView.as_view(), name='form'),
    
    # Página de sucesso
    path('sucesso/', views.ContactSuccessView.as_view(), name='success'),
]
