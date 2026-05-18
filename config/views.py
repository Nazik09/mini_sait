from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from rest_framework import permissions, filters
from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response
from rest_framework import status
from django.http import HttpResponse
from .models import Task
from .serializers import TaskSerializer


def hello(request):
    return HttpResponse('privet config')

class TaskPagination(PageNumberPagination):
    page_size = 5

class TaskViewSet(ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes= [permissions.IsAuthenticated]
    pagination_class = TaskPagination
    filter_backends =   [filters.OrderingFilter]
    ordering_fields = ['created_at']

    def get_queryset(self):
        user = self.request.user
        queryset = Task.objects.filter(owner=user)
        status_filter = self.request.query_params.get('status')
        if  status_filter == 'done':
            gyerysetqueryset = queryset.filter(is_done=True)
        elif status_filter == 'active':
            queryset = queryset.filter(is_done=False)
        return queryset
    
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


 