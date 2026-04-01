from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import StripeWebhookView, CreateCheckoutSessionView, OrderViewSet, AdminOrderViewSet

router = DefaultRouter()
router.register(r'orders', OrderViewSet, basename='order')
router.register(r'admin/orders', AdminOrderViewSet, basename='admin-order')

urlpatterns = [
    path('', include(router.urls)),
    path('checkout/stripe/webhook/', StripeWebhookView.as_view(), name='stripe-webhook'),
    path('checkout/stripe/create-session/', CreateCheckoutSessionView.as_view(), name='stripe-create-session'),
]

