from django.contrib import admin
from .models import RFQInquiry, Country

@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    list_display = ['name', 'code', 'is_active']
    list_filter = ['is_active']
    search_fields = ['name', 'code']
    list_editable = ['is_active']

@admin.register(RFQInquiry)
class RFQInquiryAdmin(admin.ModelAdmin):
    list_display = ['buyer_name', 'company_name', 'email', 'country', 'status', 'created_at']
    list_filter = ['status', 'country']
    search_fields = ['buyer_name', 'company_name', 'email']
    list_editable = ['status']