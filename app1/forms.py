from django import forms
from .models import *


class ProductForm(forms.Form):
    product_name = forms.CharField(max_length=150, label='Product',
                                   widget=forms.TextInput(attrs={'class': 'form-control', 'rows': 5}))

    supplier = forms.ModelChoiceField(empty_label='Suppliers', label='Suppliers',
                                      queryset=Suppliers.objects.all(),
                                      widget=forms.Select(attrs={'class': 'form-control'}))

    category = forms.ModelChoiceField(empty_label='Categories', label='Categories',
                                      queryset=Categories.objects.all(),
                                      widget=forms.Select(attrs={'class': 'form-control'}))

    quantity_per_unit = forms.CharField(max_length=100, required=False)

    unit_price = forms.DecimalField(max_digits=10, decimal_places=2)

    units_in_stock = forms.IntegerField(initial=0)

    units_on_order = forms.IntegerField(initial=0)

    reorder_level = forms.IntegerField(initial=0)

    discontinued = forms.BooleanField(required=False)
