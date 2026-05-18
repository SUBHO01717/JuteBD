from django import forms
from .models import RFQInquiry, Country
from apps.products.models import Product, Category

class RFQForm(forms.ModelForm):
    category = forms.ModelChoiceField(
        queryset=Category.objects.filter(is_active=True),
        empty_label="Select a category",
        required=False,
        widget=forms.Select(attrs={'class': 'form-control', 'id': 'category-select'})
    )
    
    country = forms.ModelChoiceField(
        queryset=Country.objects.filter(is_active=True),
        empty_label="Select your country",
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    
    class Meta:
        model = RFQInquiry
        fields = [
            'buyer_name', 'company_name', 'email', 'whatsapp_number', 
            'country', 'product', 'quantity_requested',
            'moq_request', 'shipping_destination', 'message'
        ]
        widgets = {
            'message': forms.Textarea(attrs={'rows': 5}),
            'product': forms.Select(attrs={'class': 'form-control', 'id': 'product-select'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Make product field optional since it will be filtered by category
        self.fields['product'].required = False
        self.fields['product'].empty_label = "Select a product"
        # Initially, don't load all products
        self.fields['product'].queryset = Product.objects.none()