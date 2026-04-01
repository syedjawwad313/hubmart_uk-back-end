from rest_framework import viewsets, permissions
from .models import Banner, Promotion
from .serializers import BannerSerializer, PromotionSerializer

class BannerViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Banner.objects.filter(is_active=True).order_by('position', '-created_at')
    serializer_class = BannerSerializer
    permission_classes = [permissions.AllowAny]

class PromotionViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Promotion.objects.filter(is_active=True)
    serializer_class = PromotionSerializer
    permission_classes = [permissions.AllowAny]
