from django.contrib import admin
from .models import Profile, Skill, About


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'github', 'linkedin']
    search_fields = ['user__username', 'user__email', 'bio']
    fieldsets = (
        ('Usuário', {
            'fields': ('user',)
        }),
        ('Informações Pessoais', {
            'fields': ('bio', 'photo', 'cv')
        }),
        ('Redes Sociais', {
            'fields': ('github', 'linkedin', 'twitter')
        }),
    )


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'proficiency']
    list_filter = ['category']
    search_fields = ['name']
    list_editable = ['proficiency']


@admin.register(About)
class AboutAdmin(admin.ModelAdmin):
    list_display = ['title', 'updated_at']

from .models import TimelineEvent

@admin.register(TimelineEvent)
class TimelineEventAdmin(admin.ModelAdmin):
    list_display = ['date', 'title', 'order']
    list_editable = ['order']
    search_fields = ['title', 'description']
