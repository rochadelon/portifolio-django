# accounts/urls.py
from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from . import views

app_name = 'accounts'

urlpatterns = [
    # Login
    path('login/', LoginView.as_view(template_name='accounts/login.html'), name='login'),
    
    # Logout
    path('logout/', LogoutView.as_view(next_page='core:index'), name='logout'),
    
    # Cadastro
    path('signup/', views.SignupView.as_view(), name='signup'),
    
    # (Opcional) Perfil do usuário
    path('perfil/', views.ProfileView.as_view(), name='profile'),
]
