from django.views.generic import TemplateView
from projects.models import Project

class IndexView(TemplateView):
    template_name = 'core/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Using filter to avoid error if no projects exist yet
        context['featured_projects'] = Project.objects.filter(is_featured=True)[:3]
        return context

from .models import About, TimelineEvent

class AboutView(TemplateView):
    template_name = 'core/about.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['about'] = About.objects.first()
        context['timeline_events'] = TimelineEvent.objects.all()
        return context
