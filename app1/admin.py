from django.contrib import admin
from .models import *

class NorthWind(admin.ModelAdmin):
    list_display = ('product_id', 'product_name', 'unit_price', 'units_in_stock')
    list_display_links = ['product_name', 'unit_price']
    search_fields = ['product_name']

admin.site.register(Products, NorthWind)
admin.site.register([Categories, Customers, Suppliers])