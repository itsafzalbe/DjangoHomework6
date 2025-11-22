from django.shortcuts import render, redirect
from .models import *
from app1.forms import *

def index(request):
    products = Products.objects.all()
    categories = Categories.objects.all()
    suppliers = Suppliers.objects.all()

    context = {
        'products': products,
        'categories': categories,
        'suppliers': suppliers,
        'title': 'My Shop'
    }
    return render(request, 'index.html', context)


def add_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            # form.save()
            product = Products.objects.create(**form.cleaned_data)
            return redirect('index')

    else:
        form = ProductForm()

    return render(request, 'add_product.html', {'form': form})