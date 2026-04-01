from django.contrib import admin
from .models import Order, OrderItem, PaymentLog

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ('product', 'quantity', 'price_at_purchase')

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'status', 'total_amount', 'created_at', 'is_paid')
    list_filter = ('status', 'created_at')
    search_fields = ('user__email', 'full_name', 'email')
    list_editable = ('status',)
    inlines = [OrderItemInline]
    
    actions = ['mark_as_shipped', 'mark_as_processing']

    def mark_as_shipped(self, request, queryset):
        queryset.update(status='SHIPPED')
    mark_as_shipped.short_description = "Mark selected orders as Shipped"

    def mark_as_processing(self, request, queryset):
        queryset.update(status='PROCESSING')
    mark_as_processing.short_description = "Mark selected orders as Processing"

@admin.register(PaymentLog)
class PaymentLogAdmin(admin.ModelAdmin):
    list_display = ('order', 'gateway', 'transaction_id', 'amount', 'status', 'created_at')
    readonly_fields = ('order', 'gateway', 'transaction_id', 'amount', 'status', 'raw_response', 'created_at')
