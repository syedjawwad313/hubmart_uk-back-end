from django.core.management.base import BaseCommand
from products.models import Product
from django.db.models import F
import logging

logger = logging.getLogger(__name__)

class Command(BaseCommand):
    help = 'Flags low stock items based on thresholds and logs data for dashboard'

    def handle(self, *args, **options):
        # Identify low stock items
        low_stock_query = Product.objects.filter(stock_quantity__lte=F('low_stock_threshold'), is_active=True)
        count = low_stock_query.count()

        if count > 0:
            self.stdout.write(self.style.WARNING(f"⚠️ Found {count} products with low stock!"))
            for product in low_stock_query:
                # We can trigger alerts, emails, or update a cache for the Admin UI here
                self.stdout.write(f" - {product.name} (ID: {product.id}) - Remaining: {product.stock_quantity}")
        else:
            self.stdout.write(self.style.SUCCESS("All active products are above their stock threshold."))
        
        # This command can be scheduled (cron job) to run every hour
        # or triggered by signals after every sale
