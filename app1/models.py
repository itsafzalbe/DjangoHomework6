from django.db import models


class Categories(models.Model):
    category_id = models.AutoField(primary_key=True)
    category_name = models.CharField(max_length=50)
    description = models.TextField(blank=True, null=True)
    picture = models.ImageField(upload_to='category_pics/%Y/%m/%d', blank=True, null=True)

    def __str__(self):
        return self.category_name


    class Meta:
        verbose_name = 'CATEGORY'
        verbose_name_plural = "CATEGORIES"
        ordering = ['-category_id']

class Suppliers(models.Model):
    supplier_id = models.AutoField(primary_key=True)
    company_name = models.CharField(max_length=50)
    contact_name = models.CharField(max_length=50, blank=True, null=True)
    contact_title = models.CharField(max_length=50, blank=True, null=True)
    address = models.CharField(max_length=200, blank=True, null=True)
    city = models.CharField(max_length=50, blank=True, null=True)
    region = models.CharField(max_length=50, blank=True, null=True)
    postal_code = models.CharField(max_length=20, blank=True, null=True)
    country = models.CharField(max_length=15, blank=True, null=True)
    phone = models.CharField(max_length=23, blank=True, null=True)
    fax = models.CharField(max_length=50, blank=True, null=True)
    homepage = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.company_name

    class Meta:
        verbose_name = 'SUPPLIER'
        verbose_name_plural = "SUPPLIERS"
        ordering = ['-supplier_id']

class Customers(models.Model):
    customer_id = models.AutoField(primary_key=True)
    company_name = models.CharField(max_length=50)
    contact_name = models.CharField(max_length=50, blank=True, null=True)
    contact_title = models.CharField(max_length=50, blank=True, null=True)
    address = models.CharField(max_length=200, blank=True, null=True)
    city = models.CharField(max_length=50, blank=True, null=True)
    region = models.CharField(max_length=50, blank=True, null=True)
    postal_code = models.CharField(max_length=20, blank=True, null=True)
    country = models.CharField(max_length=15, blank=True, null=True)
    phone = models.CharField(max_length=23, blank=True, null=True)
    fax = models.CharField(max_length=50, blank=True, null=True)

    def __str__(self):
        return self.company_name

    class Meta:
        verbose_name = 'CUSTOMER'
        verbose_name_plural = "CUSTOMERS"
        ordering = ['-customer_id']

class Products(models.Model):
    product_id = models.AutoField(primary_key=True)
    product_name = models.CharField(max_length=50)
    supplier_id = models.ForeignKey(Suppliers, on_delete=models.CASCADE, related_name='products')
    category_id = models.ForeignKey(Categories, on_delete=models.CASCADE, related_name='products')
    customer_id = models.ForeignKey(Customers, on_delete=models.CASCADE, related_name='products')
    quantity_per_unit = models.CharField(max_length=100, blank=True, null=True)
    unit_price = models.DecimalField(max_digits=20, decimal_places=2, blank=True, null=True)
    units_in_stock = models.IntegerField(default=0)
    units_on_order = models.IntegerField(default=0)
    reorder_level = models.IntegerField(default=0)
    discontinued = models.BooleanField(default=False)

    def __str__(self):
        return self.product_name

    class Meta:
        verbose_name = 'PRODUCT'
        verbose_name_plural = "PRODUCTS"
        ordering = ['-product_id']


