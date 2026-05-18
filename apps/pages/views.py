from django.shortcuts import render
from apps.products.models import Product, Category

def home(request):
    featured_products = Product.objects.filter(is_featured=True, is_active=True)[:8]
    categories = Category.objects.filter(is_active=True)[:6]
    return render(request, 'pages/home.html', {
        'featured_products': featured_products,
        'categories': categories,
    })

def about(request):
    return render(request, 'pages/about.html')

def sustainability(request):
    return render(request, 'pages/sustainability.html')

def contact(request):
    return render(request, 'pages/contact.html')

def terms(request):
    return render(request, 'pages/terms.html')

def privacy(request):
    return render(request, 'pages/privacy.html')

def moq_policy(request):
    return render(request, 'pages/moq_policy.html')