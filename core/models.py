from django.db import models
from django.contrib.auth.models import User


WATER_POINT_TYPES = [
    ('borehole', 'Borehole'),
    ('public_tap', 'Public Tap'),
    ('water_kiosk', 'Water Kiosk'),
    ('well', 'Well'),
    ('other', 'Other'),
]

AVAILABILITY_STATUS = [
    ('available', 'Available'),
    ('unavailable', 'Unavailable'),
    ('limited', 'Limited Supply'),
]

ISSUE_TYPES = [
    ('leakage', 'Water Leakage'),
    ('damaged', 'Damaged Equipment'),
    ('no_water', 'No Water Supply'),
    ('contamination', 'Water Quality Concern'),
    ('other', 'Other'),
]

MAINTENANCE_STATUS = [
    ('pending', 'Pending'),
    ('in_progress', 'In Progress'),
    ('resolved', 'Resolved'),
]

USER_ROLES = [
    ('resident', 'Resident'),
    ('operator', 'Water Point Operator'),
]

#Create your models here
class WaterPoint(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    water_point_type = models.CharField(
        choices=WATER_POINT_TYPES,
        max_length=50
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class AvailabilityReport(models.Model):
    water_point = models.ForeignKey(
        WaterPoint,
        on_delete=models.CASCADE,
        related_name='availability_reports'
    )
    reported_by = models.ForeignKey(User, on_delete=models.CASCADE)
    status = models.CharField(
        choices=AVAILABILITY_STATUS,
        max_length=20
    )
    notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.water_point.name} - {self.status}"


class MaintenanceRequest(models.Model):
    water_point = models.ForeignKey(
        WaterPoint,
        on_delete=models.CASCADE,
        related_name='maintenance_requests'
    )
    reported_by = models.ForeignKey(User, on_delete=models.CASCADE)
    issue_type = models.CharField(
        choices=ISSUE_TYPES,
        max_length=30
    )
    description = models.TextField()
    status = models.CharField(
        choices=MAINTENANCE_STATUS,
        max_length=20,
        default='pending'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.issue_type} - {self.water_point.name}"

class Profile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )
    role = models.CharField(
        max_length=20,
        choices=USER_ROLES,
        default='resident'
    )

    def __str__(self):
        return self.user.username