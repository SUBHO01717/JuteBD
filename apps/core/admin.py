from django.contrib import admin
from .models import SEOSettings, SiteSettings

@admin.register(SEOSettings)
class SEOSettingsAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Site Information', {'fields': ('site_title', 'site_description', 'keywords')}),
        ('Analytics', {'fields': ('google_analytics_id',)}),
    )

@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Basic Information', {'fields': ('site_name', 'logo', 'favicon')}),
        ('Contact Information', {'fields': ('whatsapp_number', 'email', 'phone', 'address')}),
    )