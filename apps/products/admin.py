from django.contrib import admin
from .models import Category, Subcategory, Product, ProductImage

class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 5
    fields = ['image', 'alt_text', 'order']
    ordering = ['order']

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'order', 'is_active']
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ['order', 'is_active']

@admin.register(Subcategory)
class SubcategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'order', 'is_active']
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ['order', 'is_active']

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'subcategory', 'moq', 'is_active', 'is_featured']
    prepopulated_fields = {'slug': ('name',)}
    list_filter = ['category', 'subcategory', 'is_active', 'is_featured']
    list_editable = ['moq', 'is_active', 'is_featured']
    inlines = [ProductImageInline]
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'category', 'subcategory', 'main_image')
        }),
        ('Description', {
            'fields': ('short_description', 'description')
        }),
        ('Product Details', {
            'fields': ('material', 'dimensions', 'weight', 'color', 'moq', 'moq_info', 'price_range', 'fob_port', 'lead_time', 'packaging_details', 'certification')
        }),
        ('SEO', {
            'fields': ('seo_title', 'seo_description')
        }),
        ('Status', {
            'fields': ('is_featured', 'is_new', 'is_active')
        }),
    )

@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):
    list_display = ['product', 'image', 'alt_text', 'order']
    list_editable = ['alt_text', 'order']
    list_filter = ['product']   