from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.utils import timezone
from django.core.files.base import ContentFile
from apps.products.models import Category, Subcategory, Product, ProductImage
from apps.blog.models import BlogCategory, BlogTag, BlogPost
from apps.inquiries.models import RFQInquiry
from apps.core.models import SiteSettings, SEOSettings
from PIL import Image, ImageDraw
from io import BytesIO
import os

User = get_user_model()


class Command(BaseCommand):
    help = 'Populate database with dummy data for testing'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Starting to populate dummy data...'))
        
        # Create superuser
        self.create_superuser()
        
        # Create Products and Categories
        self.create_product_data()
        
        # Create Blog Categories and Posts
        self.create_blog_data()
        
        # Create RFQ Inquiries
        self.create_rfq_inquiries()
        
        # Create Site Settings
        self.create_site_settings()
        
        self.stdout.write(self.style.SUCCESS('✓ Dummy data populated successfully!'))

    def create_placeholder_image(self, text, width=400, height=300, color=(100, 150, 200)):
        """Create a simple placeholder image"""
        img = Image.new('RGB', (width, height), color=color)
        draw = ImageDraw.Draw(img)
        
        # Draw text in center
        bbox = draw.textbbox((0, 0), text)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        position = ((width - text_width) // 2, (height - text_height) // 2)
        draw.text(position, text, fill=(255, 255, 255))
        
        # Return as BytesIO
        img_io = BytesIO()
        img.save(img_io, format='JPEG', quality=85)
        img_io.seek(0)
        return img_io

    def create_superuser(self):
        """Create a superuser if it doesn't exist"""
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser(
                username='admin',
                email='admin@test.com',
                password='admin123'
            )
            self.stdout.write(self.style.SUCCESS('✓ Superuser created (admin/admin123)'))
        else:
            self.stdout.write('→ Superuser already exists')

    def create_product_data(self):
        """Create product categories, subcategories, and products with images"""
        self.stdout.write('\n--- Creating Product Data ---')
        
        # Create Categories
        categories_data = [
            {
                'name': 'Jute Bags',
                'description': '<p>High-quality jute bags for various purposes</p>',
            },
            {
                'name': 'Eco-Friendly Packaging',
                'description': '<p>Sustainable and biodegradable packaging solutions</p>',
            },
            {
                'name': 'Home Textiles',
                'description': '<p>Natural jute home textile products</p>',
            },
        ]
        
        categories = {}
        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={
                    'description': cat_data['description'],
                    'is_active': True,
                }
            )
            categories[cat_data['name']] = category
            if created:
                self.stdout.write(f'  ✓ Created category: {category.name}')
            else:
                self.stdout.write(f'  → Category already exists: {category.name}')

        # Create Subcategories
        subcategories_data = {
            'Jute Bags': ['Shopping Bags', 'Storage Bags', 'Travel Bags'],
            'Eco-Friendly Packaging': ['Biodegradable Boxes', 'Kraft Paper Bags', 'Burlap Sacks'],
            'Home Textiles': ['Table Mats', 'Cushion Covers', 'Rugs & Carpets'],
        }
        
        subcategories = {}
        for cat_name, subcat_names in subcategories_data.items():
            for subcat_name in subcat_names:
                subcategory, created = Subcategory.objects.get_or_create(
                    category=categories[cat_name],
                    name=subcat_name,
                )
                subcategories[f"{cat_name}:{subcat_name}"] = subcategory
                if created:
                    self.stdout.write(f'  ✓ Created subcategory: {subcat_name}')

        # Create Products with images
        products_data = [
            # Jute Bags
            {
                'category': 'Jute Bags',
                'subcategory': 'Shopping Bags',
                'name': 'Premium Jute Shopping Bag',
                'short_description': 'Eco-friendly jute shopping bag with handles',
                'description': '<p>Our premium jute shopping bags are perfect for retail and daily use.</p><p>Made from 100% natural jute fibers.</p>',
                'material': '100% Natural Jute',
                'dimensions': '40cm x 35cm x 15cm',
                'weight': '250g',
                'color': 'Natural Brown',
                'moq': 500,
                'price_range': '$0.50 - $0.75',
                'packaging_details': 'Packed in cartons of 50 pieces',
                'certification': 'ISO 9001, Eco-friendly certified',
                'is_featured': True,
                'is_new': True,
            },
            {
                'category': 'Jute Bags',
                'subcategory': 'Storage Bags',
                'name': 'Jute Storage Bag with Zipper',
                'short_description': 'Durable storage bag with secure zipper closure',
                'description': '<p>Perfect for organizing and storing items.</p><p>Features a durable zipper and reinforced seams.</p>',
                'material': 'Jute + Cotton Blend',
                'dimensions': '30cm x 25cm x 20cm',
                'weight': '180g',
                'color': 'Natural with Red Trim',
                'moq': 300,
                'price_range': '$0.60 - $0.85',
                'packaging_details': 'Bulk carton packaging',
                'certification': 'ISO 9001',
                'is_featured': False,
                'is_new': False,
            },
            {
                'category': 'Jute Bags',
                'subcategory': 'Travel Bags',
                'name': 'Travel Duffel Bag',
                'short_description': 'Large capacity jute duffel bag for travel',
                'description': '<p>Spacious travel companion made from premium jute.</p><p>Multiple compartments and carrying handles.</p>',
                'material': '100% Jute Canvas',
                'dimensions': '60cm x 40cm x 30cm',
                'weight': '800g',
                'color': 'Dark Brown',
                'moq': 200,
                'price_range': '$8.00 - $12.00',
                'packaging_details': 'Individual box packaging',
                'certification': 'ISO 9001',
                'is_featured': True,
                'is_new': True,
            },
            # Eco-Friendly Packaging
            {
                'category': 'Eco-Friendly Packaging',
                'subcategory': 'Biodegradable Boxes',
                'name': 'Biodegradable Corrugated Box',
                'short_description': 'Eco-friendly corrugated boxes for shipping',
                'description': '<p>100% recyclable and biodegradable corrugated boxes.</p><p>Perfect for e-commerce and shipping.</p>',
                'material': 'Recycled Corrugated Paper',
                'dimensions': '30cm x 20cm x 15cm',
                'weight': '200g',
                'color': 'Natural Kraft',
                'moq': 1000,
                'price_range': '$0.30 - $0.45',
                'packaging_details': 'Flat pack, 50 pieces per bundle',
                'certification': 'FSC Certified, Biodegradable',
                'is_featured': False,
                'is_new': False,
            },
            {
                'category': 'Eco-Friendly Packaging',
                'subcategory': 'Kraft Paper Bags',
                'name': 'Kraft Paper Shopping Bag',
                'short_description': 'Premium kraft paper bags with handles',
                'description': '<p>Sturdy kraft paper bags ideal for retail packaging.</p><p>Reinforced handles and bottom.</p>',
                'material': 'Kraft Paper',
                'dimensions': '26cm x 32cm x 10cm',
                'weight': '80g',
                'color': 'Kraft Brown',
                'moq': 2000,
                'price_range': '$0.08 - $0.12',
                'packaging_details': 'Bundle of 100 bags',
                'certification': 'Eco-friendly, Recyclable',
                'is_featured': True,
                'is_new': False,
            },
            {
                'category': 'Eco-Friendly Packaging',
                'subcategory': 'Burlap Sacks',
                'name': 'Burlap Coffee Bag',
                'short_description': 'Premium burlap sack for coffee and grains',
                'description': '<p>Breathable burlap sacks perfect for bulk commodities.</p><p>Maintains freshness and aroma.</p>',
                'material': 'Natural Burlap',
                'dimensions': '45cm x 70cm (Open)',
                'weight': '250g',
                'color': 'Natural Beige',
                'moq': 500,
                'price_range': '$0.40 - $0.60',
                'packaging_details': 'Packed flat, 50 pieces per carton',
                'certification': 'Food Grade, Eco-friendly',
                'is_featured': False,
                'is_new': True,
            },
            # Home Textiles
            {
                'category': 'Home Textiles',
                'subcategory': 'Table Mats',
                'name': 'Jute Table Placemat',
                'short_description': 'Natural jute placemats for dining tables',
                'description': '<p>Beautiful handwoven jute placemats add natural elegance to any dining setup.</p><p>Durable and easy to clean.</p>',
                'material': 'Hand-woven Jute',
                'dimensions': '45cm x 30cm',
                'weight': '150g per piece',
                'color': 'Natural & Multi-color options',
                'moq': 100,
                'price_range': '$1.50 - $2.50',
                'packaging_details': 'Pack of 6 pieces per carton',
                'certification': 'Handmade, Fair Trade',
                'is_featured': True,
                'is_new': False,
            },
            {
                'category': 'Home Textiles',
                'subcategory': 'Cushion Covers',
                'name': 'Jute Cushion Cover',
                'short_description': 'Rustic jute cushion covers for home decor',
                'description': '<p>Add a natural touch to your home with our jute cushion covers.</p><p>Available in various sizes and patterns.</p>',
                'material': 'Jute with Cotton Backing',
                'dimensions': '40cm x 40cm (standard)',
                'weight': '120g',
                'color': 'Natural with designs',
                'moq': 50,
                'price_range': '$2.00 - $3.50',
                'packaging_details': 'Individual packaging',
                'certification': 'Handmade',
                'is_featured': False,
                'is_new': True,
            },
            {
                'category': 'Home Textiles',
                'subcategory': 'Rugs & Carpets',
                'name': 'Jute Area Rug',
                'short_description': 'Large jute area rug for living spaces',
                'description': '<p>Beautiful handwoven jute rugs that add warmth and texture to any room.</p><p>Durable and stain-resistant.</p>',
                'material': '100% Natural Jute',
                'dimensions': '200cm x 150cm',
                'weight': '5kg',
                'color': 'Natural Brown with patterns',
                'moq': 10,
                'price_range': '$45.00 - $65.00',
                'packaging_details': 'Rolled in protective wrap',
                'certification': 'Handwoven, Eco-friendly',
                'is_featured': True,
                'is_new': False,
            },
        ]
        
        for prod_data in products_data:
            product, created = Product.objects.get_or_create(
                name=prod_data['name'],
                defaults={
                    'category': categories[prod_data['category']],
                    'subcategory': subcategories.get(f"{prod_data['category']}:{prod_data['subcategory']}"),
                    'short_description': prod_data['short_description'],
                    'description': prod_data['description'],
                    'material': prod_data['material'],
                    'dimensions': prod_data['dimensions'],
                    'weight': prod_data['weight'],
                    'color': prod_data['color'],
                    'moq': prod_data['moq'],
                    'price_range': prod_data['price_range'],
                    'packaging_details': prod_data['packaging_details'],
                    'certification': prod_data['certification'],
                    'is_featured': prod_data['is_featured'],
                    'is_new': prod_data['is_new'],
                    'is_active': True,
                    'seo_title': prod_data['name'],
                    'seo_description': prod_data['short_description'],
                }
            )
            
            if created:
                # Add main image
                try:
                    img_io = self.create_placeholder_image(prod_data['name'][:20], width=500, height=400, color=(120, 140, 160))
                    filename = f"product_{product.id}_main.jpg"
                    product.main_image.save(filename, ContentFile(img_io.read()), save=True)
                    self.stdout.write(f'  ✓ Created product: {product.name}')
                except Exception as e:
                    self.stdout.write(self.style.WARNING(f'  ⚠ Created product but could not save image: {product.name}'))
            else:
                self.stdout.write(f'  → Product already exists: {product.name}')

    def create_blog_data(self):
        """Create blog categories, tags, and posts"""
        self.stdout.write('\n--- Creating Blog Data ---')
        
        # Get or create admin user
        admin = User.objects.get(username='admin')
        
        # Create Blog Categories
        blog_categories_data = [
            'Sustainability',
            'Products',
            'Industry News',
            'Company Updates',
            'How-To Guides',
        ]
        
        blog_categories = {}
        for cat_name in blog_categories_data:
            cat, created = BlogCategory.objects.get_or_create(name=cat_name)
            blog_categories[cat_name] = cat
            if created:
                self.stdout.write(f'  ✓ Created blog category: {cat_name}')

        # Create Blog Tags
        tags_data = [
            'jute',
            'sustainable',
            'eco-friendly',
            'export',
            'bangladesh',
            'packaging',
            'biodegradable',
            'fair-trade',
            'quality',
            'innovation',
        ]
        
        blog_tags = {}
        for tag_name in tags_data:
            tag, created = BlogTag.objects.get_or_create(name=tag_name)
            blog_tags[tag_name] = tag
            if created:
                self.stdout.write(f'  ✓ Created blog tag: {tag_name}')

        # Create Blog Posts
        blog_posts_data = [
            {
                'title': 'Benefits of Sustainable Jute Products',
                'excerpt': 'Discover why jute is the most sustainable material for packaging and textiles.',
                'content': '''<h2>Why Jute?</h2>
<p>Jute is one of the most sustainable materials available today. It is biodegradable, compostable, and requires minimal processing.</p>
<p>Our commitment to sustainability means we only source the finest jute from certified suppliers in Bangladesh.</p>
<h3>Key Benefits:</h3>
<ul>
<li>100% biodegradable and compostable</li>
<li>Requires minimal water and pesticides</li>
<li>Carbon-negative crop</li>
<li>Supports local farmers and communities</li>
</ul>''',
                'category': blog_categories['Sustainability'],
                'tags': ['jute', 'sustainable', 'eco-friendly'],
                'is_published': True,
            },
            {
                'title': 'New Product Launch: Premium Jute Shopping Bags',
                'excerpt': 'We are excited to announce our latest collection of premium jute shopping bags.',
                'content': '''<h2>Introducing Our Latest Collection</h2>
<p>Our new shopping bags combine functionality with elegant design. Each bag is crafted with premium jute material sourced from the finest farms.</p>
<h3>Product Highlights:</h3>
<ul>
<li>Premium grade jute material</li>
<li>Reinforced stitching for durability</li>
<li>Available in multiple sizes and colors</li>
<li>Environmentally friendly alternative to plastic</li>
</ul>
<p>Perfect for retail stores, farmers markets, or everyday shopping!</p>''',
                'category': blog_categories['Products'],
                'tags': ['jute', 'export', 'quality'],
                'is_published': True,
            },
            {
                'title': 'Global Demand for Eco-Friendly Packaging Increases',
                'excerpt': 'Industry trends show a 45% increase in demand for sustainable packaging solutions.',
                'content': '''<h2>Market Trends in 2026</h2>
<p>The global market for eco-friendly packaging is growing rapidly. Companies worldwide are switching to sustainable alternatives.</p>
<p>Bangladesh is positioned to lead this green revolution in the packaging industry.</p>
<h3>Key Statistics:</h3>
<ul>
<li>45% increase in eco-friendly packaging demand</li>
<li>Major retailers adopting sustainable solutions</li>
<li>Legislation encouraging green packaging</li>
<li>Consumer preference shifting towards sustainability</li>
</ul>''',
                'category': blog_categories['Industry News'],
                'tags': ['packaging', 'sustainable', 'innovation'],
                'is_published': True,
            },
            {
                'title': 'Fair Trade Practices in Jute Production',
                'excerpt': 'Learn how we ensure fair wages and safe working conditions for our jute farmers.',
                'content': '''<h2>Our Commitment to Fair Trade</h2>
<p>We believe in ethical business practices. Every jute product we export is produced with fair wages and safe working conditions.</p>
<h3>What We Do:</h3>
<ul>
<li>Direct partnerships with farmer cooperatives</li>
<li>Fair market prices above minimum wages</li>
<li>Safe and healthy working environment</li>
<li>Community development programs</li>
<li>Transparent supply chain</li>
</ul>''',
                'category': blog_categories['Company Updates'],
                'tags': ['fair-trade', 'sustainability', 'bangladesh'],
                'is_published': True,
            },
            {
                'title': 'How to Care for Your Jute Products',
                'excerpt': 'Tips and tricks for maintaining your jute bags and textiles for years to come.',
                'content': '''<h2>Maintenance Guide for Jute Products</h2>
<p>Jute products are durable and long-lasting with proper care. Follow these simple guidelines to extend their lifespan.</p>
<h3>Cleaning:</h3>
<ul>
<li>Vacuum or brush to remove dust</li>
<li>Spot clean with mild soap and water</li>
<li>Air dry completely before use</li>
<li>Avoid machine washing</li>
</ul>
<h3>Storage:</h3>
<ul>
<li>Store in a dry location</li>
<li>Keep away from direct sunlight</li>
<li>Ensure proper ventilation</li>
<li>Protect from moisture</li>
</ul>''',
                'category': blog_categories['How-To Guides'],
                'tags': ['jute', 'quality', 'sustainable'],
                'is_published': True,
            },
            {
                'title': 'Technology Innovation in Eco-Packaging',
                'excerpt': 'Exploring new technologies that enhance the sustainability of our packaging solutions.',
                'content': '''<h2>Latest Innovations</h2>
<p>We continuously invest in new technologies to improve our eco-friendly packaging solutions.</p>
<h3>Recent Advancements:</h3>
<ul>
<li>Biodegradable coating technologies</li>
<li>Enhanced durability treatments</li>
<li>Water-based adhesives</li>
<li>Automated quality control systems</li>
</ul>''',
                'category': blog_categories['Industry News'],
                'tags': ['innovation', 'biodegradable', 'eco-friendly'],
                'is_published': True,
            },
            {
                'title': 'Bangladesh: The Jute Capital of the World',
                'excerpt': 'Discover why Bangladesh is the leading producer of high-quality jute products.',
                'content': '''<h2>A Rich Heritage</h2>
<p>Bangladesh has a long-standing tradition of jute production dating back centuries. Today, we remain the world's largest producer and exporter of jute products.</p>
<h3>Why Bangladesh?</h3>
<ul>
<li>Perfect climate for jute cultivation</li>
<li>Skilled artisans with generations of experience</li>
<li>Cost-effective production</li>
<li>Strong quality standards</li>
<li>Commitment to sustainability</li>
</ul>''',
                'category': blog_categories['Company Updates'],
                'tags': ['bangladesh', 'export', 'jute'],
                'is_published': True,
            },
            {
                'title': 'Comparing Natural vs Synthetic Packaging Materials',
                'excerpt': 'An in-depth comparison of why natural jute packaging is superior to synthetic alternatives.',
                'content': '''<h2>Material Comparison</h2>
<p>When choosing packaging materials, it's important to understand the differences between natural and synthetic options.</p>
<h3>Natural Jute:</h3>
<ul>
<li>100% biodegradable</li>
<li>Renewable resource</li>
<li>Non-toxic production</li>
<li>Beautiful natural aesthetics</li>
</ul>
<h3>Synthetic Materials:</h3>
<ul>
<li>Non-biodegradable</li>
<li>Petroleum-based</li>
<li>Chemical processing required</li>
<li>Environmental concern</li>
</ul>''',
                'category': blog_categories['Industry News'],
                'tags': ['eco-friendly', 'biodegradable', 'sustainable'],
                'is_published': True,
            },
        ]
        
        post_count = 0
        for post_data in blog_posts_data:
            post, created = BlogPost.objects.get_or_create(
                title=post_data['title'],
                defaults={
                    'author': admin,
                    'excerpt': post_data['excerpt'],
                    'content': post_data['content'],
                    'category': post_data['category'],
                    'is_published': post_data['is_published'],
                    'meta_title': post_data['title'],
                    'meta_description': post_data['excerpt'],
                }
            )
            if created:
                post.tags.set([blog_tags[tag] for tag in post_data['tags']])
                self.stdout.write(f'  ✓ Created blog post: {post.title}')
                post_count += 1
            
            # Add featured image if it doesn't have one
            if not post.featured_image:
                try:
                    img_io = self.create_placeholder_image(post.title[:25], width=800, height=500, color=(80, 120, 180))
                    filename = f"blog_featured_{post.id}.jpg"
                    post.featured_image.save(filename, ContentFile(img_io.read()), save=True)
                    if not created:
                        self.stdout.write(f'  ✓ Added image to: {post.title}')
                except Exception as e:
                    self.stdout.write(self.style.WARNING(f'  ⚠ Could not save image for: {post.title}'))
        
        if post_count > 0:
            self.stdout.write(f'  Created {post_count} new blog posts')

    def create_rfq_inquiries(self):
        """Create sample RFQ inquiries"""
        self.stdout.write('\n--- Creating RFQ Inquiries ---')
        
        inquiries_data = [
            {
                'buyer_name': 'John Smith',
                'company_name': 'Green Packaging Co.',
                'email': 'john@greenpackaging.com',
                'whatsapp_number': '+11234567890',
                'country': 'USA',
                'product_name_other': 'Jute Shopping Bags',
                'quantity_requested': '5000 pieces',
                'moq_request': '1000 pieces',
                'shipping_destination': 'New York, USA',
                'message': 'Looking for high-quality jute shopping bags for our retail stores. Need urgent quote.',
                'status': 'new',
            },
            {
                'buyer_name': 'Emma Wilson',
                'company_name': 'Sustainable Fashion Ltd.',
                'email': 'emma@sustainablefashion.com',
                'whatsapp_number': '+61234567890',
                'country': 'Australia',
                'product_name_other': 'Eco-Friendly Tote Bags',
                'quantity_requested': '10000 pieces',
                'moq_request': '5000 pieces',
                'shipping_destination': 'Sydney, Australia',
                'message': 'We are interested in bulk orders of eco-friendly bags for our clothing brand.',
                'status': 'contacted',
            },
            {
                'buyer_name': 'Marc Dubois',
                'company_name': 'Boutique Paris',
                'email': 'marc@boutiqueparis.fr',
                'whatsapp_number': '+33123456789',
                'country': 'France',
                'product_name_other': 'Premium Jute Storage Boxes',
                'quantity_requested': '2000 units',
                'moq_request': '500 units',
                'shipping_destination': 'Paris, France',
                'message': 'Premium storage solutions for our luxury goods.',
                'status': 'quoted',
            },
            {
                'buyer_name': 'Klaus Mueller',
                'company_name': 'Eco Solutions GmbH',
                'email': 'klaus@ecosolutions.de',
                'whatsapp_number': '+49123456789',
                'country': 'Germany',
                'product_name_other': 'Biodegradable Packaging Boxes',
                'quantity_requested': '15000 boxes',
                'moq_request': '3000 boxes',
                'shipping_destination': 'Berlin, Germany',
                'message': 'Need sustainable packaging for e-commerce business.',
                'status': 'new',
            },
            {
                'buyer_name': 'Sarah Johnson',
                'company_name': 'Heritage Imports',
                'email': 'sarah@heritageimports.co.uk',
                'whatsapp_number': '+441234567890',
                'country': 'UK',
                'product_name_other': 'Jute Table Mats',
                'quantity_requested': '3000 sets',
                'moq_request': '500 sets',
                'shipping_destination': 'London, UK',
                'message': 'Looking for artisanal jute table mats for home decor retail.',
                'status': 'converted',
            },
            {
                'buyer_name': 'Juan Garcia',
                'company_name': 'Latin America Trade Co.',
                'email': 'juan@latinamericatrade.com',
                'whatsapp_number': '+34912345678',
                'country': 'other',
                'product_name_other': 'Kraft Paper Shopping Bags',
                'quantity_requested': '50000 pieces',
                'moq_request': '10000 pieces',
                'shipping_destination': 'Madrid, Spain',
                'message': 'Large order for retail chain expansion. Looking for consistent quality and timely delivery.',
                'status': 'quoted',
            },
            {
                'buyer_name': 'Priya Sharma',
                'company_name': 'Indian Retail Network',
                'email': 'priya@indianretail.in',
                'whatsapp_number': '+919876543210',
                'country': 'other',
                'product_name_other': 'Jute Travel Duffel Bags',
                'quantity_requested': '2500 units',
                'moq_request': '500 units',
                'shipping_destination': 'New Delhi, India',
                'message': 'Interested in premium travel bags for our luxury travel brand.',
                'status': 'contacted',
            },
            {
                'buyer_name': 'Lisa Anderson',
                'company_name': 'Eco Innovation Inc.',
                'email': 'lisa@ecoinnovation.com',
                'whatsapp_number': '+12015550123',
                'country': 'USA',
                'product_name_other': 'Burlap Coffee Bags',
                'quantity_requested': '30000 bags',
                'moq_request': '5000 bags',
                'shipping_destination': 'Seattle, USA',
                'message': 'Specialty coffee roaster looking for premium burlap bags with custom printing.',
                'status': 'new',
            },
            {
                'buyer_name': 'Roberto Silva',
                'company_name': 'Sustentavel Brasil',
                'email': 'roberto@sustentavel.com.br',
                'whatsapp_number': '+5511987654321',
                'country': 'other',
                'product_name_other': 'Jute Rugs & Carpets',
                'quantity_requested': '500 units',
                'moq_request': '100 units',
                'shipping_destination': 'São Paulo, Brazil',
                'message': 'High-quality jute rugs for home and office furniture distribution.',
                'status': 'quoted',
            },
            {
                'buyer_name': 'Angela Chen',
                'company_name': 'Asia Pacific Distribution',
                'email': 'angela@apac-distribution.sg',
                'whatsapp_number': '+6512345678',
                'country': 'other',
                'product_name_other': 'Jute Cushion Covers',
                'quantity_requested': '5000 pieces',
                'moq_request': '1000 pieces',
                'shipping_destination': 'Singapore',
                'message': 'Looking for wholesale cushion covers for home decor wholesale business.',
                'status': 'contacted',
            },
        ]
        
        inquiry_count = 0
        for inquiry_data in inquiries_data:
            inquiry, created = RFQInquiry.objects.get_or_create(
                email=inquiry_data['email'],
                defaults=inquiry_data
            )
            if created:
                self.stdout.write(f'  ✓ Created RFQ inquiry from: {inquiry.buyer_name}')
                inquiry_count += 1
            else:
                self.stdout.write(f'  → RFQ inquiry already exists: {inquiry.buyer_name}')
        
        if inquiry_count > 0:
            self.stdout.write(f'  Created {inquiry_count} new RFQ inquiries')

    def create_site_settings(self):
        """Create site settings"""
        self.stdout.write('\n--- Creating Site Settings ---')
        
        # Create Site Settings
        site_settings, created = SiteSettings.objects.get_or_create(
            pk=1,
            defaults={
                'site_name': 'JuteBD Export',
                'whatsapp_number': '+8801700000001',
                'email': 'info@jutebd.com',
                'phone': '+8801700000001',
                'address': 'Dhaka, Bangladesh',
            }
        )
        if created:
            self.stdout.write('  ✓ Created site settings')
        else:
            self.stdout.write('  → Site settings already exist')

        # Create SEO Settings
        seo_settings, created = SEOSettings.objects.get_or_create(
            pk=1,
            defaults={
                'site_title': 'Premium Jute Products - Bangladesh Export',
                'site_description': 'High-quality jute and eco-friendly products exporter from Bangladesh',
                'keywords': 'jute products, eco-friendly, sustainable packaging, Bangladesh',
                'google_analytics_id': 'UA-XXXXXXXXX-X',
            }
        )
        if created:
            self.stdout.write('  ✓ Created SEO settings')
        else:
            self.stdout.write('  → SEO settings already exist')
