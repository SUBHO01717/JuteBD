from django.contrib import admin
from .models import BlogPost, BlogCategory, BlogTag

@admin.register(BlogCategory)
class BlogCategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}

@admin.register(BlogTag)
class BlogTagAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}

@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'is_published', 'published_at']
    prepopulated_fields = {'slug': ('title',)}
    list_filter = ['is_published', 'category']
    list_editable = ['is_published']