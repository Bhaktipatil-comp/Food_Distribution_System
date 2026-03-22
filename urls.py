# backend/meals/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MealViewSet, MealClaimViewSet

router = DefaultRouter()
router.register(r'meals', MealViewSet, basename='meal')
router.register(r'claims', MealClaimViewSet, basename='claim')

urlpatterns = [
    path('', include(router.urls)),
]

# backend/backend/urls.py
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('meals.urls')),
]