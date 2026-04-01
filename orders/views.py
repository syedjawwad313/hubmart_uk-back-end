import stripe
from django.conf import settings
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, viewsets, permissions
from .models import Order, OrderItem
from .serializers import OrderSerializer, OrderCreateSerializer, AdminOrderSerializer
from products.models import Product

stripe.api_key = settings.STRIPE_SECRET_KEY

class OrderViewSet(viewsets.ModelViewSet):
    permission_classes = [permissions.IsAuthenticated]

    def get_serializer_class(self):
        if self.action == 'create':
            return OrderCreateSerializer
        return OrderSerializer

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user).prefetch_related('items__product')

    def perform_create(self, serializer):
        items_data = serializer.validated_data.pop('items')
        
        # Create order first, then items
        order = serializer.save(user=self.request.user)
        total_amount = 0
        
        for item in items_data:
            try:
                product = Product.objects.get(id=item['product_id'])
                # Stock check before order creation (optimistic)
                if product.stock_quantity < item['quantity']:
                    raise serializers.ValidationError(f"Not enough stock for {product.name}")
                
                price = product.price
                total_amount += price * item['quantity']
                
                OrderItem.objects.create(
                    order=order,
                    product=product,
                    quantity=item['quantity'],
                    price_at_purchase=price
                )
            except Product.DoesNotExist:
                raise serializers.ValidationError(f"Product ID {item['product_id']} does not exist")
        
        order.total_amount = total_amount
        order.save()

class AdminOrderViewSet(viewsets.ModelViewSet):
    permission_classes = [permissions.IsAdminUser]
    serializer_class = AdminOrderSerializer

    def get_queryset(self):
        return Order.objects.all().order_by('-created_at').prefetch_related('items__product')

class StripeWebhookView(APIView):
    authentication_classes = [] 
    permission_classes = []

    @csrf_exempt
    def post(self, request, *args, **kwargs):
        payload = request.body
        sig_header = request.META.get('HTTP_STRIPE_SIGNATURE')
        endpoint_secret = settings.STRIPE_WEBHOOK_SECRET

        try:
            event = stripe.Webhook.construct_event(payload, sig_header, endpoint_secret)
        except (ValueError, stripe.error.SignatureVerificationError) as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

        if event['type'] == 'checkout.session.completed':
            session = event['data']['object']
            order_id = session.metadata.get('order_id')
            
            try:
                order = Order.objects.get(id=order_id)
                order.status = 'PAID'
                order.stripe_payment_intent_id = session.payment_intent
                order.save()
            except Order.DoesNotExist:
                return Response({'error': 'Order not found'}, status=status.HTTP_404_NOT_FOUND)

        return HttpResponse(status=200)

class CreateCheckoutSessionView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, *args, **kwargs):
        user = request.user
        order_id = request.data.get('order_id')
        
        try:
            order = Order.objects.get(id=order_id, user=user)
            
            line_items = []
            for item in order.items.all():
                line_items.append({
                    'price_data': {
                        'currency': 'gbp',
                        'product_data': {'name': item.product.name},
                        'unit_amount': int(item.price_at_purchase * 100),
                    },
                    'quantity': item.quantity,
                })

            checkout_session = stripe.checkout.Session.create(
                payment_method_types=['card'],
                line_items=line_items,
                mode='payment',
                success_url=settings.FRONTEND_URL + '/checkout/success?session_id={CHECKOUT_SESSION_ID}',
                cancel_url=settings.FRONTEND_URL + '/checkout/cancel',
                metadata={'order_id': order.id},
            )

            return Response({'id': checkout_session.id, 'url': checkout_session.url})
        except Exception as e:
            # If using dummy keys, simulate a successful Stripe session for local development
            if getattr(settings, 'STRIPE_SECRET_KEY', None) == 'sk_test_...':
                mock_session = f"mock_session_{order_id}" if order_id else "mock_session_unknown"
                mock_url = f"http://localhost:5173/checkout/success?session_id={mock_session}"
                return Response({'id': mock_session, 'url': mock_url})
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
