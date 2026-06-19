from django.db import models
from django.utils import timezone

class Item(models.Model):
    name = models.CharField(max_length=55)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0)

    def __str__(self):
        return self.name

class Sale(models.Model):
    item = models.ForeignKey("Item", on_delete=models.CASCADE)
    quantity = models.IntegerField()
    balance = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)