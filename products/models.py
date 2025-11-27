
from django.db import models
from users.models import User

class Product(models.Model):
    PRODUCT_CHOICES=(
        ('Electronics','Electronics'),
        ('Clothing','Clothing'),
        ('Books','Books'),
    )
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField()
    added_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name="products_added_by")
    category = models.CharField(max_length=50 , choices=PRODUCT_CHOICES)

    def __str__(self):
        return self.name

