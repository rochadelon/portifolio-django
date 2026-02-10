from django.contrib import admin
from .models import Project, ProjectImage


class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 1


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'is_featured', 'created_at']
    list_filter = ['category', 'is_featured', 'created_at']
    search_fields = ['title', 'description', 'technologies', 'tagline']
    list_editable = ['is_featured']
    inlines = [ProjectImageInline]
    fieldsets = (
        ('Informações Principais', {
            'fields': ('title', 'tagline', 'category', 'thumbnail', 'is_featured')
        }),
        ('Case Study (STAR)', {
            'fields': ('situation', 'task', 'action', 'result', 'technologies')
        }),
        ('Campos Antigos (Opcional)', {
            'classes': ('collapse',),
            'fields': ('problem', 'solution', 'metrics')
        }),
        ('Links e Arquivos', {
            'fields': ('github_url', 'live_url', 'notebook_url', 'presentation_slides')
        }),
        ('Conteúdo', {
            'fields': ('description',)
        }),
    )


@admin.register(ProjectImage)
class ProjectImageAdmin(admin.ModelAdmin):
    list_display = ['project', 'caption']
    list_filter = ['project']
