from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from .models import Task
import csv

@login_required
def dashboard_selector(request):
    if hasattr(request.user, 'role') and request.user.role == 'ADMIN':
        return redirect('dashboard_analytics')
    return render(request, 'management/employee_dashboard.html')

def dashboard_analytics(request):
    tasks = Task.objects.all()
    context = {'tasks': tasks, 'suggestion': "Checking connection..."}
    return render(request, 'management/dashboard.html', context)

# Ee function missing valla error vasthondi, idhi add cheyyi
def export_tasks_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="tasks.csv"'
    writer = csv.writer(response)
    writer.writerow(['Title', 'Priority', 'Status'])
    tasks = Task.objects.all().values_list('title', 'priority', 'status')
    for task in tasks:
        writer.writerow(task)
    return response