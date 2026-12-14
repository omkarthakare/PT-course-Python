from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import StudentViewSet

router = DefaultRouter()
router.register('studentsApi', StudentViewSet)

urlpatterns = [
    path('', include(router.urls)),
]