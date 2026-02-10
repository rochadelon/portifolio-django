from django.views.generic import ListView, DetailView
from django.http import HttpResponse, Http404
from django.core.files.base import ContentFile
import fitz
import io
from .models import Roadmap, Certificado


class CertificadoListView(ListView):
    """Lista todos os certificados agrupados por roadmap"""
    model = Roadmap
    template_name = 'Certificados/certificado_list.html'
    context_object_name = 'roadmaps'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_certificados'] = Certificado.objects.count()
        context['total_horas'] = sum(
            c.workload_hours for c in Certificado.objects.all()
        )
        return context


class RoadmapDetailView(DetailView):
    """Detalhe de um roadmap com seus certificados"""
    model = Roadmap
    template_name = 'Certificados/roadmap_detail.html'
    context_object_name = 'roadmap'


class CertificadoDetailView(DetailView):
    """Detalhe de um certificado específico"""
    model = Certificado
    template_name = 'Certificados/certificado_detail.html'
    context_object_name = 'certificado'


def pdf_thumbnail(request, pk):
    """Renderiza a primeira página do PDF do certificado como PNG e salva como cache"""
    try:
        cert = Certificado.objects.get(pk=pk)
    except Certificado.DoesNotExist:
        raise Http404

    # Se já tem thumbnail, usar ele
    if cert.thumbnail:
        try:
            cert.thumbnail.open()
            img_bytes = cert.thumbnail.read()
            return HttpResponse(img_bytes, content_type="image/png")
        except Exception:
            # Se falhar ao ler thumbnail, regenerar
            pass

    # Se não tem PDF, erro
    if not cert.pdf_file:
        raise Http404

    # Gerar PNG a partir do PDF
    file_field = cert.pdf_file
    try:
        if hasattr(file_field, 'path') and file_field.path:
            doc = fitz.open(file_field.path)
        else:
            file_field.open()
            data = file_field.read()
            doc = fitz.open(stream=data, filetype='pdf')
    except Exception:
        raise Http404

    page = doc.load_page(0)
    mat = fitz.Matrix(2, 2)
    pix = page.get_pixmap(matrix=mat, alpha=False)
    img_bytes = pix.tobytes("png")
    
    # Salvar como thumbnail (cache)
    try:
        img_file = ContentFile(img_bytes, name=f'cert_{pk}_thumbnail.png')
        cert.thumbnail.save(f'cert_{pk}_thumbnail.png', img_file, save=True)
    except Exception:
        # Se falhar ao salvar, apenas retornar a imagem
        pass
    
    return HttpResponse(img_bytes, content_type="image/png")
