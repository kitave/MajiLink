from django.contrib import admin

from core.models import WaterPoint, AvailabilityReport, MaintenanceRequest, Profile

# Register your models here.
admin.site.register(WaterPoint)
admin.site.register(AvailabilityReport)
admin.site.register(MaintenanceRequest)
admin.site.register(Profile)