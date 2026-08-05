
from django.db import models
from django.contrib.auth.models import User 
import uuid 

# Create your models here.
class Product (models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveBigIntegerField(default=0)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name 

    def is_in_stock(self):
        return self.stock > 0

    def reduce_stock(self, quantity):
        if quantity <= self.stock:
            self.stock -= quantity
            self.save()
        else:
            raise ValueError("Not enough stock available.")

    def stock_status(self):
        if self.stock > 0:
            return "In Stock"
        elif self.stock == 0:
            return "Out of Stock"
        else:
            return "Invalid Stock Value" 
        



class Order(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'), 

    ]

    customer = models.ForeignKey(User, on_delete=models.CASCADE)
    order_number =models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending') 
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.id} - {self.customer.username}" 
    
    def total_price(self):
        total=0
        for item in self.items.all():
            total += item.product.price * item.quantity
            return total 

        

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.quantity} x {self.product.name} (Order #{self.order.id})"

