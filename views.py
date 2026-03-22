# backend/meals/views.py
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Count, Q
from datetime import date
from .models import Meal, MealClaim
from .serializers import MealSerializer, MealClaimSerializer

class MealViewSet(viewsets.ModelViewSet):
    queryset = Meal.objects.all()
    serializer_class = MealSerializer
    
    def get_queryset(self):
        """Filter active meals for beneficiaries"""
        queryset = Meal.objects.all()
        active_only = self.request.query_params.get('active', None)
        if active_only == 'true':
            queryset = queryset.filter(is_active=True, quantity__gt=0)
        return queryset
    
    @action(detail=False, methods=['get'])
    def statistics(self, request):
        """Get impact statistics"""
        today = date.today()
        
        stats = {
            'total_meals_posted': Meal.objects.filter(
                created_at__date=today
            ).count(),
            'total_meals_claimed': MealClaim.objects.filter(
                claimed_at__date=today
            ).count(),
            'active_meals': Meal.objects.filter(
                is_active=True, quantity__gt=0
            ).count(),
            'total_servings_available': sum(
                m.quantity for m in Meal.objects.filter(is_active=True)
            )
        }
        return Response(stats)

class MealClaimViewSet(viewsets.ModelViewSet):
    queryset = MealClaim.objects.all()
    serializer_class = MealClaimSerializer
    
    def create(self, request, *args, **kwargs):
        """Claim a meal with validation"""
        meal_id = request.data.get('meal')
        user = request.data.get('user')
        
        try:
            meal = Meal.objects.get(id=meal_id)
            
            # Check if meal is available
            if not meal.is_active or meal.quantity <= 0:
                return Response(
                    {'error': 'Meal is not available'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            # Check if user already claimed this meal
            if MealClaim.objects.filter(meal=meal, user=user).exists():
                return Response(
                    {'error': 'You have already claimed this meal'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            # Create claim
            serializer = self.get_serializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            self.perform_create(serializer)
            
            # Reduce meal quantity
            meal.quantity -= 1
            if meal.quantity == 0:
                meal.is_active = False
            meal.save()
            
            return Response(serializer.data, status=status.HTTP_201_CREATED)
            
        except Meal.DoesNotExist:
            return Response(
                {'error': 'Meal not found'},
                status=status.HTTP_404_NOT_FOUND
            )