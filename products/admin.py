from django.contrib import admin
from .models import Category, Product, InventoryLog

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'stock_quantity', 'low_stock_threshold', 'is_active')
    list_editable = ('price', 'stock_quantity', 'low_stock_threshold', 'is_active')
    list_filter = ('category', 'is_active')
    search_fields = ('name', 'description')
    prepopulated_fields = {'slug': ('name',)}

@admin.register(InventoryLog)
class InventoryLogAdmin(admin.ModelAdmin):
    list_display = ('product', 'action', 'change_amount', 'reason', 'timestamp')
    readonly_fields = ('product', 'action', 'change_amount', 'reason', 'timestamp')
    list_filter = ('action', 'timestamp')
