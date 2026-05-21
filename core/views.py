from django.shortcuts import render

from RS.models import Redesocials
from services.models import Service
from blog.models import Post


# Create your views here.

def home(request):

    redes = Redesocials.objects.all()
    servicios = Service.objects.all()

    return render(request, 'core/home.html', {
        'redes': redes,
        'servicios': servicios
    })


def about(request):
    return render(request, 'core/about.html')


def services(request):

    servicios = Service.objects.all()

    return render(request, 'core/services.html', {
        'servicios': servicios
    })


def contact(request):
    return render(request, 'core/contact.html')


def store(request):
    return render(request, 'core/store.html')


def blog(request):

    posts = Post.objects.all()

    return render(request, 'core/blog.html', {
        'posts': posts
    })