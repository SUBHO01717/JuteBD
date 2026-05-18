from django.db import models
from django.urls import reverse
from ckeditor.fields import RichTextField
from django.utils.text import slugify

# Define ProductImage FIRST (since Product references it)
class ProductImage(models.Model):
    product = models.ForeignKey('Product', on_delete=models.CASCADE, related_name='gallery_images')
    image = models.ImageField(upload_to='products/gallery/')
    alt_text = models.CharField(max_length=200, blank=True)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return f"Image {self.order}"

# Then define Category
class Category(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    description = RichTextField(blank=True)
    image = models.ImageField(upload_to='categories/')
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['order', 'name']
        verbose_name_plural = "Categories"
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        return reverse('products:category_detail', args=[self.slug])
    
    def __str__(self):
        return self.name

# Then Subcategory
class Subcategory(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='subcategories')
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='subcategories/', blank=True)
    is_active = models.BooleanField(default=True)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order', 'name']
        verbose_name_plural = "Subcategories"
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f"{self.category.slug}-{self.name}")
        super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        return reverse('products:subcategory_detail', args=[self.category.slug, self.slug])
    
    def __str__(self):
        return f"{self.category.name} - {self.name}"

# Finally Product (with corrected gallery_images)
class Product(models.Model):
    name = models.CharField(max_length=300)
    slug = models.SlugField(unique=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    subcategory = models.ForeignKey(Subcategory, on_delete=models.SET_NULL, null=True, blank=True, related_name='products')
    
    short_description = models.CharField(max_length=500)
    description = RichTextField()
    
    material = models.CharField(max_length=200)
    dimensions = models.CharField(max_length=200, blank=True)
    weight = models.CharField(max_length=100, blank=True)
    color = models.CharField(max_length=200, blank=True)
    
    moq = models.IntegerField(default=500)
    moq_info = models.CharField(max_length=200, blank=True)
    price_range = models.CharField(max_length=100, blank=True)
    fob_port = models.CharField(max_length=200, default="Chittagong, Bangladesh")
    
    lead_time = models.CharField(max_length=200, default="30-45 days")
    packaging_details = models.TextField()
    certification = models.CharField(max_length=500, blank=True)
    
    main_image = models.ImageField(upload_to='products/main/')
    
    seo_title = models.CharField(max_length=200, blank=True)
    seo_description = models.TextField(blank=True)
    
    is_featured = models.BooleanField(default=False)
    is_new = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        return reverse('products:product_detail', args=[self.category.slug, self.slug])
    
    def __str__(self):
        return self.name