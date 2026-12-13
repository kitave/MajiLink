from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from core.models import Profile, WaterPoint, AvailabilityReport, MaintenanceRequest


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(required=True)
    last_name = forms.CharField(required=True)

    role = forms.ChoiceField(
        choices=[
            ('resident', 'Resident'),
            ('operator', 'Water Point Operator'),
        ]
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control rounded-0'

    class Meta:
        model = User
        fields = (
            'username',
            'email',
            'first_name',
            'last_name',
            'password1',
            'password2',
        )

    def save(self, commit=True):
        user = super().save(commit=commit)

        if commit:
            Profile.objects.create(
                user=user,
                role=self.cleaned_data['role']
            )

        return user

    class WaterPointForm(forms.ModelForm):

        class Meta:
            model = WaterPoint
            fields = [
                'name',
                'location',
                'description',
                'water_point_type'
            ]

        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)

            for field in self.fields.values():
                field.widget.attrs['class'] = 'form-control rounded-0'

class AvailabilityReportForm(forms.ModelForm):

    class Meta:
        model = AvailabilityReport
        fields = ['water_point', 'status', 'notes']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['water_point'].queryset = WaterPoint.objects.filter(is_active=True)

        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control rounded-0'

class MaintenanceRequestForm(forms.ModelForm):
    class Meta:
        model = MaintenanceRequest
        fields = ['water_point', 'issue_type', 'description']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['water_point'].queryset = WaterPoint.objects.filter(is_active=True)

        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control rounded-0'

class MaintenanceStatusForm(forms.ModelForm):
    class Meta:
        model = MaintenanceRequest
        fields = ['status']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['status'].widget.attrs['class'] = 'form-control rounded-0'











