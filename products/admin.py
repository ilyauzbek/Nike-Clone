from django.contrib import admin
from .models import Product, Category, Basket

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("product_name", "price", "size", "category", "created_at")
    list_filter = ("category", "size")
    search_fields = ("product_name",)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)

@admin.register(Basket)
class BasketAdmin(admin.ModelAdmin):
    list_display = ("user", "product_name", "quantity", "sum", "created_timestamp")


