from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=100)
    product_id = models.CharField(max_length=20, unique=True)
    available_stocks = models.IntegerField()
    price = models.FloatField()
    tax_percentage = models.FloatField()

    def __str__(self):
        return f"{self.name} ({self.product_id})"


class Purchase(models.Model):
    customer_email = models.EmailField()
    created_at = models.DateTimeField(auto_now_add=True)
    total_amount = models.FloatField(default=0.0)
    paid_amount = models.FloatField(default=0.0)
    balance_amount = models.FloatField(default=0.0)

    def __str__(self):
        return f"Purchase #{self.id} - {self.customer_email}"


class PurchaseItem(models.Model):
    purchase = models.ForeignKey(Purchase, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    price_with_tax = models.FloatField()

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"
