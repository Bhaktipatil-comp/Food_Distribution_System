# backend/meals/serializers.py
from rest_framework import serializers
from .models import Meal, MealClaim

class MealSerializer(serializers.ModelSerializer):
    claims_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Meal
        fields = ['id', 'meal_name', 'quantity', 'serving_time', 
                  'location', 'is_active', 'provider_name', 
                  'created_at', 'claims_count']
    
    def get_claims_count(self, obj):
        return obj.claims.count()

class MealClaimSerializer(serializers.ModelSerializer):
    meal_name = serializers.CharField(source='meal.meal_name', read_only=True)
    
    class Meta:
        model = MealClaim
        fields = ['id', 'meal', 'meal_name', 'user', 'claimed_at']
        read_only_fields = ['claimed_at']