
from django.db import models
from users.models import User
from products.models import Product

# Create your models here.

class Order(models.Model):
    order_number = models.CharField(max_length=20)
    customer = models.OneToOneField(User, on_delete=models.CASCADE, related_name="customer_orders")
    employee = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="employee_orders")
    products = models.ManyToManyField(Product, related_name="orders")
    order_date = models.DateTimeField(auto_now_add=True)

    @property
    def total_price(self):
        return sum(product.price for product in self.products.all())

    def __str__(self):
        return f"Order {self.order_number} for {self.customer.email}"



class StoreBalance(models.Model):
    # todo: implement store balance tracking (transactions, etc.) based on orders 
    # todo: link store balance updates to order completions and refunds (add a history model or a foreign key/many-to-many field to link orders to balance updates)
    balance = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Store Balance: {self.balance}"

