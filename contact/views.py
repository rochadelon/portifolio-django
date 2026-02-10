from django.views.generic import CreateView, TemplateView
from django.urls import reverse_lazy
from .models import ContactMessage

class ContactFormView(CreateView):
    model = ContactMessage
    fields = ['name', 'email', 'subject', 'message']
    template_name = 'contact/contact_form.html'
    success_url = reverse_lazy('contact:success')

class ContactSuccessView(TemplateView):
    template_name = 'contact/contact_success.html'
