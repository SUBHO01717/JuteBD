from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Category, Subcategory, Product
import random

def product_list(request):
    products = Product.objects.filter(is_active=True)
    
    search_query = request.GET.get('search', '')
    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) |
            Q(short_description__icontains=search_query)
        )
    
    paginator = Paginator(products, 12)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)
    
    categories = Category.objects.filter(is_active=True)
    
    return render(request, 'products/product_list.html', {
        'products': page_obj,
        'categories': categories,
        'search_query': search_query,
        'active_category': None,
        'is_paginated': page_obj.has_other_pages(),
        'page_obj': page_obj,
    })

def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug, is_active=True)
    products = Product.objects.filter(category=category, is_active=True)
    
    return render(request, 'products/category_detail.html', {
        'category': category, 
        'products': products,
        'active_subcategory': None
    })

def subcategory_detail(request, category_slug, subcategory_slug):
    category = get_object_or_404(Category, slug=category_slug)
    subcategory = get_object_or_404(Subcategory, slug=subcategory_slug, category=category)
    products = Product.objects.filter(subcategory=subcategory, is_active=True)
    
    return render(request, 'products/subcategory_detail.html', {
        'category': category,
        'subcategory': subcategory,
        'products': products,
        'active_subcategory': subcategory
    })

def product_detail(request, category_slug, product_slug):
    product = get_object_or_404(Product, slug=product_slug, is_active=True)
    related_products = Product.objects.filter(category=product.category, is_active=True).exclude(id=product.id)[:4]
    return render(request, 'products/product_detail.html', {
        'product': product,
        'related_products': related_products
    })

def category_or_product_view(request, slug):
    """Handle single slug URLs - try exact match first, then partial match, then show coming soon"""
    # Try exact match first
    try:
        category = Category.objects.get(slug=slug, is_active=True)
    except Category.DoesNotExist:
        # Try partial match - match categories whose slug contains the provided slug
        matching_categories = Category.objects.filter(slug__contains=slug, is_active=True)
        if matching_categories.exists():
            category = matching_categories.first()
        else:
            # Category not found - show coming soon page with random categories
            all_categories = list(Category.objects.filter(is_active=True))
            random_categories = random.sample(all_categories, min(4, len(all_categories)))
            
            return render(request, 'products/coming_soon.html', {
                'slug': slug,
                'categories': random_categories,
            })
    
    products = Product.objects.filter(category=category, is_active=True)
    
    return render(request, 'products/category_detail.html', {
        'category': category, 
        'products': products,
        'active_subcategory': None
    })