from rest_framework import serializers
from .models import Order, OrderItem, PaymentLog
from products.serializers import ProductSerializer

class OrderItemSerializer(serializers.ModelSerializer):
    product_details = ProductSerializer(source='product', read_only=True)

    class Meta:
        model = OrderItem
        fields = ('id', 'product', 'product_details', 'quantity', 'price_at_purchase')

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    
    class Meta:
        model = Order
        fields = (
            'id', 'user', 'status', 'total_amount', 'full_name', 'email', 
            'address', 'city', 'postcode', 'phone_number', 
            'stripe_payment_intent_id', 'created_at', 'items'
        )
        read_only_fields = ('user', 'status', 'total_amount', 'created_at')

class AdminOrderSerializer(OrderSerializer):
    class Meta(OrderSerializer.Meta):
        read_only_fields = ('user', 'total_amount', 'created_at')

class OrderCreateSerializer(serializers.ModelSerializer):
    class ItemCreateSerializer(serializers.Serializer):
        product_id = serializers.IntegerField()
        quantity = serializers.IntegerField(min_value=1)

    items = ItemCreateSerializer(many=True)

    class Meta:
        model = Order
        fields = (
            'full_name', 'email', 'address', 'city', 'postcode', 
            'phone_number', 'items'
        )
