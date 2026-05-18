# Data migration to populate countries and update RFQInquiry

from django.db import migrations, models
import django.db.models.deletion

def populate_countries(apps, schema_editor):
    """Populate the Country table with common countries"""
    Country = apps.get_model('inquiries', 'Country')
    countries = [
        ('United States', 'US'),
        ('United Kingdom', 'GB'),
        ('Canada', 'CA'),
        ('Australia', 'AU'),
        ('Germany', 'DE'),
        ('France', 'FR'),
        ('Italy', 'IT'),
        ('Spain', 'ES'),
        ('Netherlands', 'NL'),
        ('Belgium', 'BE'),
        ('Switzerland', 'CH'),
        ('Sweden', 'SE'),
        ('Norway', 'NO'),
        ('Denmark', 'DK'),
        ('Poland', 'PL'),
        ('Japan', 'JP'),
        ('South Korea', 'KR'),
        ('China', 'CN'),
        ('India', 'IN'),
        ('Singapore', 'SG'),
        ('Hong Kong', 'HK'),
        ('Thailand', 'TH'),
        ('Vietnam', 'VN'),
        ('Philippines', 'PH'),
        ('Indonesia', 'ID'),
        ('Malaysia', 'MY'),
        ('Brazil', 'BR'),
        ('Mexico', 'MX'),
        ('Argentina', 'AR'),
        ('Chile', 'CL'),
        ('New Zealand', 'NZ'),
        ('South Africa', 'ZA'),
        ('United Arab Emirates', 'AE'),
        ('Saudi Arabia', 'SA'),
        ('Israel', 'IL'),
        ('Pakistan', 'PK'),
        ('Bangladesh', 'BD'),
    ]
    
    for name, code in countries:
        Country.objects.get_or_create(name=name, code=code, defaults={'is_active': True})

def reverse_populate(apps, schema_editor):
    """Delete populated countries on reverse"""
    pass

def migrate_country_data(apps, schema_editor):
    """Migrate old country CharField to new ForeignKey"""
    RFQInquiry = apps.get_model('inquiries', 'RFQInquiry')
    Country = apps.get_model('inquiries', 'Country')
    
    # Get or create Bangladesh as default
    bangladesh, _ = Country.objects.get_or_create(
        name='Bangladesh',
        defaults={'code': 'BD', 'is_active': True}
    )
    
    # Map old country values to new Country objects
    country_map = {
        'USA': 'United States',
        'Australia': 'Australia',
        'France': 'France',
        'Germany': 'Germany',
        'UK': 'United Kingdom',
        'other': None,
    }
    
    for inquiry in RFQInquiry.objects.all():
        old_country = inquiry.country  # This will be the old CharField value
        country = None
        
        if old_country in country_map:
            country_name = country_map[old_country]
            if country_name:
                try:
                    country = Country.objects.get(name=country_name)
                except Country.DoesNotExist:
                    country = bangladesh
            else:
                country = bangladesh
        else:
            country = bangladesh
        
        if country:
            inquiry.country_fk = country
            inquiry.save()

class Migration(migrations.Migration):

    dependencies = [
        ('inquiries', '0002_country_populate'),
    ]

    operations = [
        # Add temporary ForeignKey field as nullable
        migrations.AddField(
            model_name='rfqinquiry',
            name='country_fk',
            field=models.ForeignKey(null=True, blank=True, on_delete=django.db.models.deletion.PROTECT, to='inquiries.country'),
        ),
        # Populate countries
        migrations.RunPython(populate_countries, reverse_populate),
        # Migrate data from CharField to ForeignKey
        migrations.RunPython(migrate_country_data, migrations.RunPython.noop),
        # Remove old country field
        migrations.RemoveField(
            model_name='rfqinquiry',
            name='country',
        ),
        # Rename new field to 'country'
        migrations.RenameField(
            model_name='rfqinquiry',
            old_name='country_fk',
            new_name='country',
        ),
        # Make the field required
        migrations.AlterField(
            model_name='rfqinquiry',
            name='country',
            field=models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='inquiries.country'),
        ),
    ]
