# backend/meals/models.py
from django.db import models
from django.utils import timezone

class Meal(models.Model):
    """Stores meal availability information"""
    meal_name = models.CharField(max_length=200)
    quantity = models.IntegerField()
    serving_time = models.TimeField()
    location = models.CharField(max_length=300)
    is_active = models.BooleanField(default=True)
    provider_name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.meal_name} - {self.quantity} servings"

class MealClaim(models.Model):
    """Tracks meal claims by beneficiaries"""
    meal = models.ForeignKey(Meal, on_delete=models.CASCADE, related_name='claims')
    user = models.CharField(max_length=100)
    claimed_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-claimed_at']
        # Prevent duplicate claims
        unique_together = ['meal', 'user']
    
    def __str__(self):
        return f"{self.user} claimed {self.meal.meal_name}"