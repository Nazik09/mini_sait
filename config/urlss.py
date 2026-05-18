from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TaskViewSet, hello

router = DefaultRouter()
router.register(r'tasks', TaskViewSet, basename='tasks')

urlpatterns = [
    path('hello/', hello),          
    path('', include(router.urls)),  
]
