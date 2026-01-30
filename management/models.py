from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    ROLE_CHOICES = (
        ('ADMIN', 'Admin'),
        ('MANAGER', 'Manager'),
        ('EMPLOYEE', 'Employee'),
    )
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='EMPLOYEE')

    def __str__(self):
        return f"{self.username} ({self.role})"
# management/models.py

class Project(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Task(models.Model):
    priority_choices = [('High', 'High'), ('Medium', 'Medium'), ('Low', 'Low')]
    status_choices = [('Pending', 'Pending'), ('In Progress', 'In Progress'), ('Completed', 'Completed')]

    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    assigned_to = models.ForeignKey(User, on_delete=models.CASCADE)
    priority = models.CharField(max_length=10, choices=priority_choices, default='Medium')
    status = models.CharField(max_length=20, choices=status_choices, default='Pending')
    deadline = models.DateField()

    def __str__(self):
        return self.title