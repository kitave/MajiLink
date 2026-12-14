"""
URL configuration for majilink project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include

from core import views

urlpatterns = [
    path('admin/', admin.site.urls),
    # path('', include('core.urls')),
    path('signup', views.signup, name='signup'),
    path('signin', views.signin, name='signin'),
    path('', views.home, name='home'),
    path('signout', views.signout, name='signout'),
    path('resident-dashboard', views.resident_dashboard, name='resident_dashboard'),
    path('operator-dashboard', views.operator_dashboard, name='operator_dashboard'),
    path('water-points', views.water_points, name='water_points'),
    path('water-points/add', views.add_water_point, name='add_water_point'),
    path('water-points/<int:pk>/edit', views.edit_water_point, name='edit_water_point'),
    path('water-points/<int:pk>/delete', views.delete_water_point, name='delete_water_point'),
    path('report-availability', views.report_availability, name='report_availability'),
    path('check-availability', views.check_availability, name='check_availability'),
    path('report-issue', views.report_issue, name='report_issue'),
    path('maintenance-requests', views.maintenance_requests, name='maintenance_requests'),
    path('maintenance-requests/<int:pk>/update',
     views.update_maintenance, name='update_maintenance'),
    path('api/water-points', views.WaterPointListAPIView.as_view(), name='api_water_points'),

    path('api/availability', views.AvailabilityReportListAPIView.as_view(), name='api_availability'),

    path('api/maintenance'
         '', views.MaintenanceRequestListAPIView.as_view(), name='api_maintenance'),
    path('my-reported-issues', views.my_reported_issues, name='my_reported_issues'),
    ]
