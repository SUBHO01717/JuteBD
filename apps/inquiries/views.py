from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import JsonResponse
from .forms import RFQForm
from apps.products.models import Product, Category

def rfq_form(request):
    # Get category and product from URL parameters
    category_id = request.GET.get('category')
    product_id = request.GET.get('product')
    
    if request.method == 'POST':
        form = RFQForm(request.POST)
        if form.is_valid():
            # Only save the product if it's selected
            rfq = form.save(commit=False)
            if not rfq.product:
                rfq.product = None
            rfq.save()
            messages.success(request, 'Thank you! Your RFQ has been submitted.')
            return redirect('inquiries:rfq_success')
    else:
        form = RFQForm()
        # Pre-select category and product if provided
        if category_id:
            try:
                form.fields['category'].initial = int(category_id)
            except:
                pass
        if product_id:
            try:
                form.fields['product'].initial = int(product_id)
                # Also load products for the category
                product = Product.objects.get(id=int(product_id))
                form.fields['product'].queryset = Product.objects.filter(
                    category=product.category, is_active=True
                )
            except:
                pass
    
    return render(request, 'inquiries/rfq_form.html', {'form': form})

def get_products_by_category(request):
    """AJAX endpoint to get products by category"""
    category_id = request.GET.get('category_id')
    
    if not category_id:
        return JsonResponse({'products': []})
    
    try:
        products = Product.objects.filter(
            category_id=category_id,
            is_active=True
        ).values('id', 'name').order_by('name')
        
        return JsonResponse({
            'products': list(products)
        })
    except:
        return JsonResponse({'products': []})

def rfq_success(request):
    return render(request, 'inquiries/rfq_success.html')