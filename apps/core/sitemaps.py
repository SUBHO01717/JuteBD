from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from apps.products.models import Product
from apps.blog.models import BlogPost

class ProductSitemap(Sitemap):
    changefreq = 'weekly'
    priority = 0.8
    
    def items(self):
        return Product.objects.filter(is_active=True)
    
    def lastmod(self, obj):
        return obj.updated_at
    
    def location(self, obj):
        return obj.get_absolute_url()

class BlogSitemap(Sitemap):
    changefreq = 'daily'
    priority = 0.9
    
    def items(self):
        return BlogPost.objects.filter(is_published=True)
    
    def lastmod(self, obj):
        return obj.published_at
    
    def location(self, obj):
        return obj.get_absolute_url()

class StaticSitemap(Sitemap):
    changefreq = 'monthly'
    priority = 0.5
    
    def items(self):
        return ['pages:home', 'pages:about', 'pages:contact', 'pages:sustainability']
    
    def location(self, item):
        return reverse(item)