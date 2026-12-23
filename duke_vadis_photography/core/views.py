from django.http import JsonResponse
from django.shortcuts import render
from catalog.models import Category, Product
from bookings.models import Service

def home(request):
    return render(request, "core/home.html", {
        "categories": Category.objects.filter(is_active=True)[:8],
        "products": Product.objects.filter(is_active=True, is_featured=True)[:6],
        "services": Service.objects.filter(is_active=True)[:8],
    })

def health(request):
    return JsonResponse({"status": "ok", "service": "duke-vadis-photography"})
