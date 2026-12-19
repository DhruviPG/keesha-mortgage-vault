
from django.shortcuts import render
from .models import Service


def home(request):
    services = Service.objects.filter(is_active=True)

    context = {
        "services": services,
    }

    return render(request, "public/home.html", context)


def about(request):
    return render(request, "public/about.html")
