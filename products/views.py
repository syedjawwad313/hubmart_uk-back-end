from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Product, Category, InventoryLog
from .serializers import ProductSerializer, CategorySerializer, InventoryLogSerializer

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.filter(is_active=True)
    serializer_class = ProductSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'category__slug']
    search_fields = ['name', 'description']
    ordering_fields = ['price', 'created_at']
    lookup_field = 'slug'

    @action(detail=True, methods=['get'])
    def check_stock(self, request, slug=None):
        product = self.get_object()
        return Response({
            'stock': product.stock_quantity,
            'is_low_stock': product.is_low_stock
        })

class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    lookup_field = 'slug'

class InventoryLogViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = InventoryLog.objects.all().order_by('-timestamp')
    serializer_class = InventoryLogSerializer
    # Admin only (handled in URL or via common permission class)
