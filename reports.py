# backend/meals/reports.py
import csv
from datetime import datetime, timedelta
from django.http import HttpResponse
from django.db.models import Count, Sum
from .models import Meal, MealClaim


def generate_daily_report():
    """Generate daily impact report as CSV"""
    today = datetime.now().date()
    
    # Aggregate data
    meals_posted = Meal.objects.filter(created_at__date=today).count()
    meals_claimed = MealClaim.objects.filter(claimed_at__date=today).count()
    total_servings = Meal.objects.filter(
        created_at__date=today
    ).aggregate(Sum('quantity'))['quantity__sum'] or 0
    
    # Provider leaderboard
    top_providers = Meal.objects.filter(
        created_at__date=today
    ).values('provider_name').annotate(
        meals_count=Count('id')
    ).order_by('-meals_count')[:5]
    
    # Most claimed meals
    popular_meals = MealClaim.objects.filter(
        claimed_at__date=today
    ).values('meal__meal_name').annotate(
        claim_count=Count('id')
    ).order_by('-claim_count')[:5]
    
    return {
        'date': today,
        'meals_posted': meals_posted,
        'meals_claimed': meals_claimed,
        'total_servings': total_servings,
        'top_providers': list(top_providers),
        'popular_meals': list(popular_meals)
    }


def export_to_csv(request):
    """Export meal data to CSV"""
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="meal_report_{datetime.now().date()}.csv"'
    
    writer = csv.writer(response)
    writer.writerow([
        'Meal Name', 'Provider', 'Quantity', 'Serving Time', 
        'Location', 'Status', 'Claims', 'Created At'
    ])
    
    meals = Meal.objects.select_related().prefetch_related('claims')
    
    for meal in meals:
        writer.writerow([
            meal.meal_name,
            meal.provider_name,
            meal.quantity,
            meal.serving_time,
            meal.location,
            'Active' if meal.is_active else 'Inactive',
            meal.claims.count(),
            meal.created_at.strftime('%Y-%m-%d %H:%M')
        ])
    
    return response


def generate_weekly_analytics():
    """Generate weekly analytics data"""
    week_ago = datetime.now().date() - timedelta(days=7)
    
    daily_stats = []
    for i in range(7):
        date = week_ago + timedelta(days=i)
        meals = Meal.objects.filter(created_at__date=date).count()
        claims = MealClaim.objects.filter(claimed_at__date=date).count()
        
        daily_stats.append({
            'date': date.strftime('%Y-%m-%d'),
            'meals_posted': meals,
            'meals_claimed': claims
        })
    
    return daily_stats