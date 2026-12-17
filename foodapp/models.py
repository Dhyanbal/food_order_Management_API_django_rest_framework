
from django.db import models

class FoodOrder(models.Model):
    CATEGORY_CHOICES = [
        ('breakfast', 'Breakfast'),
        ('main course', 'Main Course'),
        ('snacks', 'Snacks'),
        ('desserts', 'Desserts'),
        ('beverages', 'Beverages'),
    ]

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('preparing', 'Preparing'),
        ('delivered', 'Delivered'),
        ('canceled', 'Canceled'),
    ]

    customer_name = models.CharField(max_length=100)
    food_name = models.CharField(max_length=100)
    category = models.CharField(max_length=100, choices=CATEGORY_CHOICES)
    quantity = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    order_date = models.DateField()
    delivery_address = models.TextField()
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='pending')

    def __str__(self):
        return self.customer_name
