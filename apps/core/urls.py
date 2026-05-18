from django.urls import path
from django.contrib.sitemaps.views import sitemap
from .sitemaps import ProductSitemap, BlogSitemap, StaticSitemap

sitemaps = {
    'products': ProductSitemap,
    'blogs': BlogSitemap,
    'static': StaticSitemap,
}

urlpatterns = [
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='sitemap'),
]