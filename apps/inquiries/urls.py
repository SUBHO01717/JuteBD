from django.urls import path
from . import views

app_name = 'inquiries'

urlpatterns = [
    path('rfq/', views.rfq_form, name='rfq_form'),
    path('rfq/success/', views.rfq_success, name='rfq_success'),
    path('api/products-by-category/', views.get_products_by_category, name='get_products_by_category'),
]