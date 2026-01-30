from django.test import TestCase, Client
from django.urls import reverse
from .models import Task
import pandas as pd

class ProjectFinalTests(TestCase):
    def setUp(self):
        Task.objects.create(title="Task 1", department="IT", status="Completed")
        Task.objects.create(title="Task 2", department="HR", status="Pending")

    def test_task_model(self):
        task = Task.objects.get(title="Task 1")
        self.assertEqual(task.department, "IT")

    def test_analytics_logic(self):
        tasks = Task.objects.all().values()
        df = pd.DataFrame(tasks)
        self.assertEqual(len(df), 2)
        self.assertIn('department', df.columns)

    def test_dashboard_view(self):
        client = Client()
        response = client.get(reverse('dashboard_analytics'))
        self.assertEqual(response.status_code, 200)
