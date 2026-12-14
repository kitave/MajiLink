from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import render, redirect, get_object_or_404
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from core.forms import RegisterForm, AvailabilityReportForm, MaintenanceRequestForm, MaintenanceStatusForm
from core.models import WaterPoint, MaintenanceRequest, AvailabilityReport
from core.serializers import WaterPointSerializer, MaintenanceRequestSerializer, AvailabilityReportSerializer


def signup(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('signup')

    else:
        form = RegisterForm()

    return render(request, 'registration/signup.html', {'form': form})

def signin(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')

    else:
        form = AuthenticationForm()

    return render(request, 'registration/login.html', {'form': form})

def signout(request):
    if request.method == 'POST':
        logout(request)
        return redirect('signin')

    return redirect('home')

@login_required
def home(request):
    if request.user.profile.role == 'operator':
        return redirect('operator_dashboard')

    return redirect('resident_dashboard')

@login_required
def resident_dashboard(request):
    return render(request, 'resident_dashboard.html')


@login_required
def operator_dashboard(request):
    if request.user.profile.role != 'operator':
        return redirect('resident_dashboard')

    return render(request, 'operator_dashboard.html')

@login_required
def water_points(request):
    points = WaterPoint.objects.filter(is_active=True)

    return render(request, 'water_points.html', {'points': points})

@login_required
def add_water_point(request):
    if request.user.profile.role != 'operator':
        return redirect('resident_dashboard')

    if request.method == 'POST':
        form = RegisterForm.WaterPointForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('water_points')

    else:
        form = RegisterForm.WaterPointForm()

    return render(request, 'add_water_point.html', {'form': form})

@login_required
def edit_water_point(request, pk):
    if request.user.profile.role != 'operator':
        return redirect('resident_dashboard')

    point = get_object_or_404(WaterPoint, pk=pk)

    if request.method == 'POST':
        form = RegisterForm.WaterPointForm(request.POST, instance=point)

        if form.is_valid():
            form.save()
            return redirect('water_points')

    else:
        form = RegisterForm.WaterPointForm(instance=point)

    return render(request, 'edit_water_point.html', {'form': form})

@login_required
def delete_water_point(request, pk):
    if request.user.profile.role != 'operator':
        return redirect('resident_dashboard')

    point = get_object_or_404(WaterPoint, pk=pk)

    if request.method == 'POST':
        point.delete()
        return redirect('water_points')

    return render(request, 'delete_water_point.html', {'point': point})

@login_required
def report_availability(request):
    if request.user.profile.role != 'resident':
        return redirect('operator_dashboard')

    if request.method == 'POST':
        form = AvailabilityReportForm(request.POST)

        if form.is_valid():
            report = form.save(commit=False)
            report.reported_by = request.user
            report.save()

            return redirect('water_points')

    else:
        form = AvailabilityReportForm()

    return render(request, 'report_availability.html', {'form': form})

@login_required
def check_availability(request):
    points = WaterPoint.objects.filter(is_active=True)

    for point in points:
        point.latest_report = point.availability_reports.order_by(
            '-created_at'
        ).first()

    return render(request, 'check_availability.html', {'points': points})

@login_required
def report_issue(request):
    if request.user.profile.role != 'resident':
        return redirect('operator_dashboard')

    if request.method == 'POST':
        form = MaintenanceRequestForm(request.POST)
        if form.is_valid():
            issue = form.save(commit=False)
            issue.reported_by = request.user
            issue.save()
            return redirect('resident_dashboard')
    else:
        form = MaintenanceRequestForm()

    return render(request, 'report_issue.html', {'form': form})

@login_required
def maintenance_requests(request):
    if request.user.profile.role != 'operator':
        return redirect('resident_dashboard')

    requests = MaintenanceRequest.objects.all().order_by('-created_at')

    return render(request, 'maintenance_requests.html', {
        'requests': requests
    })

@login_required
def update_maintenance(request, pk):
    if request.user.profile.role != 'operator':
        return redirect('resident_dashboard')

    issue = get_object_or_404(MaintenanceRequest, pk=pk)

    if request.method == 'POST':
        form = MaintenanceStatusForm(request.POST, instance=issue)
        if form.is_valid():
            form.save()
            return redirect('maintenance_requests')
    else:
        form = MaintenanceStatusForm(instance=issue)

    return render(request, 'update_maintenance.html', {
        'form': form,
        'issue': issue
    })

class WaterPointListAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        points = WaterPoint.objects.filter(is_active=True)
        serializer = WaterPointSerializer(points, many=True)
        return Response(serializer.data)

    def post(self, request):
        if request.user.profile.role != 'operator':
            return Response(
                {'error': 'Only operators can add water points.'},
                status=status.HTTP_403_FORBIDDEN
            )

        serializer = WaterPointSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class AvailabilityReportListAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        reports = AvailabilityReport.objects.all()
        serializer = AvailabilityReportSerializer(reports, many=True)
        return Response(serializer.data)

    def post(self, request):
        if request.user.profile.role != 'resident':
            return Response(
                {'error': 'Only residents can submit availability reports.'},
                status=status.HTTP_403_FORBIDDEN
            )

        serializer = AvailabilityReportSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save(reported_by=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class MaintenanceRequestListAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        requests = MaintenanceRequest.objects.all()
        serializer = MaintenanceRequestSerializer(requests, many=True)
        return Response(serializer.data)

    def post(self, request):
        if request.user.profile.role != 'resident':
            return Response(
                {'error': 'Only residents can submit maintenance requests.'},
                status=status.HTTP_403_FORBIDDEN
            )

        serializer = MaintenanceRequestSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save(reported_by=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@login_required
def my_reported_issues(request):
    issues = MaintenanceRequest.objects.filter(
        reported_by=request.user
    ).select_related('water_point').order_by('-created_at')

    return render(request, 'my_reported_issues.html', {
        'issues': issues
    })
