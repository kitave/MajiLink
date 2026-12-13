from rest_framework import serializers
from .models import Profile, WaterPoint, AvailabilityReport, MaintenanceRequest


class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = '__all__'


class WaterPointSerializer(serializers.ModelSerializer):
    class Meta:
        model = WaterPoint
        fields = '__all__'


class AvailabilityReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = AvailabilityReport
        fields = '__all__'
        read_only_fields = ['reported_by']


class MaintenanceRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = MaintenanceRequest
        fields = '__all__'
        read_only_fields = ['reported_by']