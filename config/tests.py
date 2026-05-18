from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from rest_framework import status
from .models import Task

class TaskAPITestCase(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='nazik', password='Nazik2025!')
        self.client.login(username='nazik', password='Nazik2025!')
        Task.objects.create(title='Task1', description='Desc1', is_done=False, owner=self.user)
        Task.objects.create(title='Task2', description='Desc2', is_done=True, owner=self.user)

    def test_get_tasks(self):
        response = self.client.get('/api/tasks/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 2)

    def test_filter_done_tasks(self):
        response = self.client.get('/api/tasks/?status=done')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)

    def test_create_task(self):
        response = self.client.post('/api/tasks/', {'title': 'Task3', 'description': 'Desc3', 'is_done': False})
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Task.objects.count(), 3)
