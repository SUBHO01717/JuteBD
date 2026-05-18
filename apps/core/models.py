from django.db import models

class SEOSettings(models.Model):
    site_title = models.CharField(max_length=200, default="Premium Sustainable Export Supplier")
    site_description = models.TextField(default="Premium jute and eco-friendly products exporter")
    keywords = models.TextField(default="jute products, eco-friendly, sustainable packaging")
    google_analytics_id = models.CharField(max_length=50, blank=True)
    
    class Meta:
        verbose_name_plural = "SEO Settings"
    
    def __str__(self):
        return "SEO Settings"

class SiteSettings(models.Model):
    site_name = models.CharField(max_length=100, default="EcoExport Bangladesh")
    logo = models.ImageField(upload_to='logo/', blank=True, null=True)
    favicon = models.ImageField(upload_to='favicon/', blank=True, null=True)
    whatsapp_number = models.CharField(max_length=20, default="+8801234567890")
    email = models.EmailField(default="info@ecoexportbd.com")
    phone = models.CharField(max_length=20, default="+8801234567890")
    address = models.TextField(default="Dhaka, Bangladesh")
    
    def __str__(self):
        return self.site_name