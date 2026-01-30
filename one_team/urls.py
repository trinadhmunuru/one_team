from django.contrib import admin
from django.urls import path
from management import views 

urlpatterns = [
    path('admin/', admin.site.urls),
    path('dashboard/', views.dashboard_analytics, name='dashboard_analytics'),
    path('export/', views.export_tasks_csv, name='export_tasks_csv'),
]