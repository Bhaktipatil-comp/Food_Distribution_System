# backend/meals/notifications.py
from django.core.mail import send_mail
from django.conf import settings


def send_meal_posted_notification(meal):
    """Notify beneficiaries about new meal availability"""
    subject = f"New Meal Available: {meal.meal_name}"
    message = f"""
    Good news! A new meal is now available:
    
    Meal: {meal.meal_name}
    Quantity: {meal.quantity} servings
    Time: {meal.serving_time}
    Location: {meal.location}
    Provider: {meal.provider_name}
    
    Claim it now before it's gone!
    """
    
    # In production, fetch beneficiary emails from database
    recipient_list = ['beneficiaries@example.com']
    
    try:
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            recipient_list,
            fail_silently=False,
        )
        return True
    except Exception as e:
        print(f"Email notification failed: {e}")
        return False


def send_claim_confirmation(meal, user):
    """Send confirmation email after claiming meal"""
    subject = f"Meal Claimed Successfully: {meal.meal_name}"
    message = f"""
    Hi {user},
    
    You have successfully claimed:
    
    Meal: {meal.meal_name}
    Time: {meal.serving_time}
    Location: {meal.location}
    
    Please arrive on time to collect your meal.
    
    Thank you for using our Food Distribution System!
    """
    
    # In production, use user's actual email
    recipient_email = f"{user}@example.com"
    
    try:
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            [recipient_email],
            fail_silently=False,
        )
        return True
    except Exception as e:
        print(f"Email notification failed: {e}")
        return False