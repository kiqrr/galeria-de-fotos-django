from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from django.core.mail import send_mail
from .models import Photo
from .forms import ContatoForm

# Create your views here.

def home(request):
    categoria_slug = request.GET.get('categoria')

    categorias_choices = [choice[0] for choice in Photo.CATEGORIAS]

    if categoria_slug:
        photos = Photo.objects.filter(categoria=categoria_slug)
        categorias_selecionada = categoria_slug
    else:
        photos = Photo.objects.all()
        categorias_selecionada = None

    return render(request, 'galeria/home.html', {
        'photos': photos,
        'categorias': categorias_choices,
        'categoria_selecionada': categorias_selecionada,
    })

def sobre_nos(request):
    return render(request, 'galeria/sobre_nos.html')

def contato(request):
    if request.method == 'POST':
        form = ContatoForm(request.POST)
        if form.is_valid():
            nome = form.cleaned_data['nome']
            email = form.cleaned_data['email']
            mensagem = form.cleaned_data['mensagem']

            send_mail(
                f'Mensagem de {nome}',
                f'Mensagem de {nome} ({email}):\n\n{mensagem}',
                email,
                ['seu_email_para_receber@exemplo.com'],
                fail_silently=False,
            )

            return redirect(reverse('sucesso'))
        
    else:
        form = ContatoForm()

    return render(request, 'galeria/contato.html', {'form': form})

def sucesso(request):
    return render(request, 'galeria/sucesso.html')

def photo_detail(request, pk):
    photo = get_object_or_404(Photo, pk=pk)
    return render(request, 'galeria/photo_detail.html', {'photo': photo})

def photo_search(request):
    query = request.GET.get('q')
    resultados = []
    if query:
        resultados = Photo.objects.filter(title__icontains=query)

    context = {
        'query': query,
        'resultados': resultados,
    }
    
    return render(request, 'galeria/photo_search.html', context)