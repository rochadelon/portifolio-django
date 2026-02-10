from django.db import models
from django.contrib.auth.models import User 

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE) #define o tipo de relacionamento 
    bio = models.TextField(blank=True)
    photo = models.ImageField(upload_to='profile/', blank=True)
    cv = models.FileField(upload_to='cv/', blank=True)
    
    # Redes sociais
    github = models.URLField(blank=True)
    linkedin = models.URLField(blank=True)
    twitter = models.URLField(blank=True)
    
    def __str__(self):
        return self.user.get_full_name()

class Skill(models.Model):
    """Habilidades/tecnologias"""
    name = models.CharField(max_length=100)
    proficiency = models.IntegerField(default=70)  # 0-100%
    category = models.CharField(max_length=50)  # Backend, Frontend, etc
    
    class Meta:
        ordering = ['-proficiency']
    
    def __str__(self):
        return f"{self.name} ({self.proficiency}%)"

class About(models.Model):
    title = models.CharField(max_length=200, default="Sobre Mim")
    description = models.TextField()
    profile_image = models.ImageField(upload_to='about/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Sobre"
        verbose_name_plural = "Sobre"

    def __str__(self):
        return self.title

class TimelineEvent(models.Model):
    title = models.CharField(max_length=200)
    date = models.CharField(max_length=100, help_text="Ex: 2023 - Presente")
    description = models.TextField()
    icon = models.CharField(max_length=50, default="fas fa-briefcase", help_text="Classe FontAwesome")
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', '-id']
        verbose_name = "Evento da Linha do Tempo"
        verbose_name_plural = "Linha do Tempo"

    def __str__(self):
        return f"{self.date} - {self.title}"
