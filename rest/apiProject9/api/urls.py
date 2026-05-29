from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import StudentViews

router = DefaultRouter()
router.register('students', StudentViews, basename='students')

urlpatterns = [
    path('', include(router.urls))
]