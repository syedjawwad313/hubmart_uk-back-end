from django.db.models.signals import post_save
from django.dispatch import receiver
from django.db import transaction
from .models import Order, OrderItem
from products.models import InventoryLog, Product
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync

@receiver(post_save, sender=Order)
def handle_paid_order_stock_deduct(sender, instance, **kwargs):
    # Only act if status is PAID and it was previously NOT paid (simplified)
    # In a real app, track the previous status in __init__
    if instance.status == 'PAID':
        with transaction.atomic():
            order_items = OrderItem.objects.filter(order=instance).select_related('product')
            
            for item in order_items:
                # Optimized Locking
                product = Product.objects.select_for_update().get(id=item.product.id)
                
                # Check stock before deduct (paranoia, check should also happen at checkout)
                if product.stock_quantity >= item.quantity:
                    product.stock_quantity -= item.quantity
                    product.save()
                    
                    # Log Inventory Change
                    InventoryLog.objects.create(
                        product=product,
                        change_amount=-item.quantity,
                        action='SUB',
                        reason=f"Order {instance.id} Paid"
                    )
                    
                    # Real-Time Stock Notification (Django Channels)
                    channel_layer = get_channel_layer()
                    async_to_sync(channel_layer.group_send)(
                        'admin_inventory_group', 
                        {
                            'type': 'inventory_update',
                            'product_id': product.id,
                            'new_stock': product.stock_quantity,
                            'is_low_stock': product.is_low_stock
                        }
                    )
                else:
                    # In a real system, handle overselling here (send alert to admin, log error)
                    pass
