from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.reverse import reverse
from rest_framework import permissions

@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def api_root(request, format=None):
    return Response({
        'users': reverse('profile-list', request=request, format=format),
        'store': {

            'products': reverse('product-list', request=request, format=format),
            'categories': reverse('category-list', request=request, format=format),
        },
        'shop': {
            'orders': reverse('order-list', request=request, format=format),
        },
        'cms': {
            'banners': reverse('banner-list', request=request, format=format),
            'promotions': reverse('promotion-list', request=request, format=format),
        },
        'documentation': {
            'swagger': reverse('swagger-ui', request=request, format=format),
            'redoc': reverse('redoc', request=request, format=format),
        }
    })
