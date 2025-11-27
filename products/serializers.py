from rest_framework import serializers 
from products.models import Product


class ProductSerializer(serializers.ModelSerializer):
    added_by = serializers.CharField(source='added_by.username', read_only=True)
    class Meta:
        model = Product
        fields = [
            "id",
            "name",
            "description",
            "price",
            "stock",
            "added_by",
            "category",
        ]
        
    # todo: add validations as general best practice
    def validate_name(self, value):
        if len(value) < 3:
            raise serializers.ValidationError("Product name must be at least 3 characters long.")
        return value
    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("Price must be a positive number.")
        return value
    def validate_stock(self, value):
        if value < 0:
            raise serializers.ValidationError("Stock cannot be negative.")
        return value
    def validate_category(self, value):
        valid_categories = [choice[0] for choice in Product.PRODUCT_CHOICES]
        if value not in valid_categories:
            raise serializers.ValidationError(f"Category must be one of {valid_categories}.")
        return value
        
    