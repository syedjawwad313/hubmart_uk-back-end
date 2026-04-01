import os
import django
from django.utils.text import slugify

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hubmart.settings')
django.setup()

from products.models import Product, Category
from cms.models import Banner

def seed_data():
    print("🌱 Seeding HubMart.uk initial data...")

    # 1. Create Categories
    categories = [
        {'name': 'Grains & Pulses', 'description': 'Premium British and imported grains.'},
        {'name': 'Pure Oils', 'description': 'Cold-pressed and organic oils for the finest cooking.'},
        {'name': 'Artisanal Spices', 'description': 'Hand-picked spices from around the world.'},
    ]

    cat_objs = {}
    for cat in categories:
        obj, created = Category.objects.get_or_create(
            name=cat['name'],
            defaults={'slug': slugify(cat['name']), 'description': cat['description']}
        )
        cat_objs[cat['name']] = obj
        if created:
            print(f"✅ Created Category: {cat['name']}")

    # 2. Create Products
    products = [
        {
            'name': 'Golden Basmati Rice 5kg',
            'category': 'Grains & Pulses',
            'price': 14.99,
            'stock': 25,
            'threshold': 5,
            'description': 'Aged for 2 years, this extra-long grain basmati rice is perfect for prestigious meals.'
        },
        {
            'name': 'Organic Mustard Oil 1L',
            'category': 'Pure Oils',
            'price': 6.50,
            'stock': 4, # Target Low Stock
            'threshold': 5,
            'description': 'Traditional cold-pressed mustard oil with a pungent, authentic aroma.'
        },
        {
            'name': 'Pink Himalayan Salt 1kg',
            'category': 'Artisanal Spices',
            'price': 3.25,
            'stock': 50,
            'threshold': 10,
            'description': 'Pure, unrefined mineral salt harvested from the ancient Himalayan foothills.'
        },
        {
            'name': 'Whole Green Lentils 2kg',
            'category': 'Grains & Pulses',
            'price': 5.80,
            'stock': 15,
            'threshold': 5,
            'description': 'High-protein, earthy lentils perfect for traditional British stews and dals.'
        }
    ]

    for prod in products:
        obj, created = Product.objects.get_or_create(
            name=prod['name'],
            defaults={
                'category': cat_objs[prod['category']],
                'price': prod['price'],
                'stock_quantity': prod['stock'],
                'low_stock_threshold': prod['threshold'],
                'description': prod['description'],
                'slug': slugify(prod['name']),
                'is_active': True
            }
        )
        if created:
            print(f"✅ Created Product: {prod['name']}")

    # 3. Create a Banner
    banner, created = Banner.objects.get_or_create(
        title='Spring Premium Harvest',
        defaults={
            'link': '/products',
            'is_active': True,
            'position': 1
        }
    )
    if created:
        print("✅ Created Landing Banner")

    print("\n🚀 Seeding Complete! HubMart is ready for business.")

if __name__ == '__main__':
    seed_data()
