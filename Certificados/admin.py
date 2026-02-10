from django.contrib import admin
from .models import Roadmap, Certificado


class CertificadoInline(admin.TabularInline):
    model = Certificado
    extra = 0
    fields = ['title', 'issuer', 'workload_hours', 'issue_date', 'is_featured']


@admin.register(Roadmap)
class RoadmapAdmin(admin.ModelAdmin):
    list_display = ['name', 'order', 'certificado_count']
    list_editable = ['order']
    search_fields = ['name']
    inlines = [CertificadoInline]
    
    def certificado_count(self, obj):
        return obj.certificados.count()
    certificado_count.short_description = 'Certificados'


@admin.register(Certificado)
class CertificadoAdmin(admin.ModelAdmin):
    list_display = ['title', 'issuer', 'roadmap', 'workload_hours', 'issue_date', 'is_featured']
    list_filter = ['roadmap', 'issuer', 'is_featured']
    search_fields = ['title', 'issuer', 'credential_id']
    list_editable = ['is_featured']
    date_hierarchy = 'issue_date'
    fieldsets = (
        ('Informações Básicas', {
            'fields': ('roadmap', 'title', 'issuer', 'description')
        }),
        ('Arquivos e Links', {
            'fields': ('pdf_file', 'credential_url', 'thumbnail')
        }),
        ('Detalhes', {
            'fields': ('workload_hours', 'issue_date', 'expiry_date', 'credential_id')
        }),
        ('Opções', {
            'fields': ('is_featured',)
        }),
    )
