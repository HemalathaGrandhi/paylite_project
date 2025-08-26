from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    balance = models.DecimalField(max_digits=12, decimal_places=2, default=1000.00)

class Merchant(models.Model):
    name = models.CharField(max_length=100, unique=True)
    wallet = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)

class Transaction(models.Model):
    STATUS_CHOICES = (('SUCCESS','SUCCESS'),('FAILED','FAILED'))
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    merchant = models.ForeignKey(Merchant, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='SUCCESS')
    created_at = models.DateTimeField(auto_now_add=True)
    idempotency_key = models.CharField(max_length=64, blank=True, null=True, unique=True)
