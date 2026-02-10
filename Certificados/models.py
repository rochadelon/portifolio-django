from django.db import models
from django.urls import reverse

class Roadmap(models.Model):
    """Roadmap para organizar certificados por área de estudo"""
    name = models.CharField(max_length=200, verbose_name="Nome do Roadmap")
    description = models.TextField(blank=True, verbose_name="Descrição")
    icon = models.CharField(
        max_length=50, 
        default="fas fa-road",
        help_text="Classe do ícone FontAwesome (ex: fas fa-code)"
    )
    order = models.PositiveIntegerField(default=0, verbose_name="Ordem")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['order', 'name']
        verbose_name = 'Roadmap'
        verbose_name_plural = 'Roadmaps'
    
    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse('certificados:roadmap_detail', kwargs={'pk': self.pk})


class Certificado(models.Model):
    """Certificado com detalhes completos"""
    roadmap = models.ForeignKey(
        Roadmap, 
        on_delete=models.CASCADE, 
        related_name='certificados',
        verbose_name="Roadmap"
    )
    title = models.CharField(max_length=300, verbose_name="Título")
    issuer = models.CharField(max_length=200, verbose_name="Emissor")
    description = models.TextField(blank=True, verbose_name="Descrição")
    
    # Arquivos e links
    pdf_file = models.FileField(
        upload_to='certificados/pdfs/', 
        blank=True, 
        null=True,
        verbose_name="Arquivo PDF"
    )
    credential_url = models.URLField(
        blank=True, 
        null=True,
        verbose_name="Link da Credencial"
    )
    
    # Detalhes
    workload_hours = models.PositiveIntegerField(
        default=0, 
        verbose_name="Carga Horária (horas)"
    )
    issue_date = models.DateField(verbose_name="Data de Emissão")
    expiry_date = models.DateField(
        blank=True, 
        null=True, 
        verbose_name="Data de Validade"
    )
    credential_id = models.CharField(
        max_length=100, 
        blank=True, 
        verbose_name="ID da Credencial"
    )
    
    # Imagem do certificado (opcional)
    thumbnail = models.ImageField(
        upload_to='certificados/thumbnails/', 
        blank=True, 
        null=True,
        verbose_name="Imagem do Certificado"
    )
    
    # Metadados
    is_featured = models.BooleanField(default=False, verbose_name="Destacar")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-issue_date']
        verbose_name = 'Certificado'
        verbose_name_plural = 'Certificados'
    
    def __str__(self):
        return f"{self.title} - {self.issuer}"
    
    def get_absolute_url(self):
        return reverse('certificados:detail', kwargs={'pk': self.pk})

    def get_display_image_url(self):
        """Retorna a URL para exibir como imagem: `thumbnail` ou imagem gerada do PDF."""
        if self.thumbnail:
            try:
                return self.thumbnail.url
            except Exception:
                pass
        if self.pdf_file:
            return reverse('certificados:pdf_thumbnail', kwargs={'pk': self.pk})
        return None
