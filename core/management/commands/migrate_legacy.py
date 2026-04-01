import requests
from django.core.management.base import BaseCommand
from products.models import Product, Category
from django.utils.text import slugify

class Command(BaseCommand):
    help = 'Migrates data from legacy HubMart.uk site to new PostgreSQL'

    def add_arguments(self, parser):
        parser.add_argument('--url', type=str, help='Legacy API URL', default='https://hubmart.uk/api/legacy/products')

    def handle(self, *args, **options):
        legacy_url = options['url']
        self.stdout.write(self.style.NOTICE(f"Connecting to legacy portal: {legacy_url}"))
        
        # Placeholder for actual legacy data fetching logic
        # Sample structure expected: list of dicts { 'name': '...', 'price': '...', 'category': '...' }
        try:
            # Example response mock-up logic
            # response = requests.get(legacy_url)
            # products_data = response.json()
            
            # Simulated Data for Demonstration
            products_data = [
                {'name': 'Golden Basmati Rice 5kg', 'price': 12.99, 'category': 'Grains', 'stock': 50},
                {'name': 'Mustard Oil 1L', 'price': 4.50, 'category': 'Oils', 'stock': 30},
            ]

            for data in products_data:
                category, _ = Category.objects.get_or_create(
                    name=data['category'],
                    defaults={'slug': slugify(data['category'])}
                )
                
                product, created = Product.objects.update_or_create(
                    name=data['name'],
                    defaults={
                        'category': category,
                        'price': data['price'],
                        'stock_quantity': data['stock'],
                        'slug': slugify(data['name']),
                        'is_active': True
                    }
                )

                if created:
                    self.stdout.write(self.style.SUCCESS(f"Successfully migrated product: {product.name}"))
                else:
                    self.stdout.write(f"Updated product: {product.name}")

        except Exception as e:
            self.stdout.write(self.style.ERROR(f"Migration failed: {str(e)}"))
