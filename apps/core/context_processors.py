from .models import SEOSettings, SiteSettings
from apps.products.models import Category
import random

def site_context(request):
    try:
        seo_settings = SEOSettings.objects.first()
    except:
        seo_settings = None
    
    try:
        site_settings = SiteSettings.objects.first()
    except:
        site_settings = None
    
    # Get 3 random active categories
    try:
        all_categories = list(Category.objects.filter(is_active=True))
        random_categories = random.sample(all_categories, min(3, len(all_categories)))
    except:
        random_categories = []
    
    return {
        'site_name': site_settings.site_name if site_settings else 'EcoExport Bangladesh',
        'whatsapp_number': site_settings.whatsapp_number if site_settings else '+8801234567890',
        'email': site_settings.email if site_settings else 'info@ecoexportbd.com',
        'address': site_settings.address if site_settings else 'Dhaka, Bangladesh',
        'seo_settings': seo_settings,
        'random_categories': random_categories,
    }