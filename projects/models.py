from django.db import models

# projects/models.py
from django.db import models
from django.urls import reverse

class Project(models.Model):
    CATEGORY_CHOICES = [
        ('web', 'Web Development'),
        ('mobile', 'Mobile App'),
        ('data', 'Data Science'),
        ('ml', 'Machine Learning'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(choices=CATEGORY_CHOICES)
    
    # Imagem principal
    thumbnail = models.ImageField(upload_to='projects/')
    
    # Textos curtos e badges
    tagline = models.CharField(max_length=200, help_text="Frase curta de impacto (1 linha)")
    technologies = models.CharField(
        max_length=500,
        help_text="Separar por vírgulas: Python, Django, React"
    )

    # Detalhes do Case Study (Método STAR)
    situation = models.TextField(verbose_name="Situação/Problema", help_text="Contexto e o problema original.", blank=True)
    task = models.TextField(verbose_name="Tarefa/Objetivo", help_text="O que precisava ser feito.", blank=True)
    action = models.TextField(verbose_name="Ação/Implementação", help_text="O que você fez e como (tecnologias, estratégias).", blank=True)
    result = models.TextField(verbose_name="Resultado", help_text="O impacto, métricas e benefícios alcançados.", blank=True)
    
    # Mantendo para compatibilidade ou uso futuro se necessário, mas poderiamos migrar dados.
    problem = models.TextField(blank=True, help_text="Descreva o problema (Depreciado, use Situação)")
    solution = models.TextField(blank=True, help_text="Descreva a solução (Depreciado, use Ação)")
    metrics = models.CharField(max_length=200, blank=True, help_text="Ex: 'Redução de 50% na latência' (Depreciado, use Resultado)")
    
    # Links
    github_url = models.URLField(blank=True, null=True, verbose_name="GitHub URL")
    live_url = models.URLField(blank=True, null=True, verbose_name="Demo/Blog URL")
    notebook_url = models.URLField(blank=True, null=True, verbose_name="Notebook/Relatório URL")
    
    # Arquivos
    presentation_slides = models.FileField(upload_to='projects/presentations/', blank=True, null=True, verbose_name="Apresentação (PDF)")

    # Metadados
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_featured = models.BooleanField(default=False)  # Destacar no início
    
    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Projetos'
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('projects:detail', kwargs={'pk': self.pk})

class ProjectImage(models.Model):
    """Galeria de imagens para cada projeto"""
    project = models.ForeignKey(
        Project,
        related_name='images',
        on_delete=models.CASCADE
    )
    image = models.ImageField(upload_to='projects/gallery/')
    caption = models.CharField(max_length=200, blank=True)
    
    def __str__(self):
        return f"{self.project.title} - Image"
