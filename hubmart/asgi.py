"""
ASGI config for hubmart project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.0/howto/deployment/asgi/
"""

import os
from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack
from django.urls import path, re_path
from core.consumers import InventoryConsumer, OrderConsumer, SupportConsumer

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hubmart.settings')

application = ProtocolTypeRouter({
    "http": get_asgi_application(),
    "websocket": AuthMiddlewareStack(
        URLRouter([
            re_path(r'ws/admin/inventory/?$', InventoryConsumer.as_asgi()),
            re_path(r'ws/admin/orders/?$', OrderConsumer.as_asgi()),
            re_path(r'ws/support/?$', SupportConsumer.as_asgi()),
        ])
    ),
})

