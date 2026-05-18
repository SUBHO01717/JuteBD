from django.db import models
from apps.products.models import Product

class Country(models.Model):
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=2, unique=True)  # ISO 3166-1 alpha-2
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['name']
        verbose_name_plural = "Countries"
    
    def __str__(self):
        return self.name

class RFQInquiry(models.Model):
    STATUS_CHOICES = [
        ('new', 'New'),
        ('contacted', 'Contacted'),
        ('quoted', 'Quotation Sent'),
        ('converted', 'Converted'),
    ]
    
    buyer_name = models.CharField(max_length=200)
    company_name = models.CharField(max_length=300, blank=True)
    email = models.EmailField()
    whatsapp_number = models.CharField(max_length=20)
    country = models.ForeignKey(Country, on_delete=models.PROTECT)
    
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True, blank=True)
    product_name_other = models.CharField(max_length=200, blank=True)
    quantity_requested = models.CharField(max_length=200)
    moq_request = models.CharField(max_length=200, blank=True)
    shipping_destination = models.CharField(max_length=200)
    
    message = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    notes = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.buyer_name} - {self.product or self.product_name_other}"