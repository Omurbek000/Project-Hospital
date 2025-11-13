from django_filters import FilterSet
from .models import *


class UserFilter(FilterSet):
    class Meta:
        model = User
        fields = {
            'username': ['exact', 'icontains'],
            'email': ['exact', 'icontains'],
            'role': ['exact'],
            'phone_number': ['exact', 'icontains'],
        }


class PatientProfileFilter(FilterSet):
    class Meta:
        model = PatientProfile
        fields = {
            'blood_type': ['exact'],
            'user': ['exact'],
        }


class DepartmentFilter(FilterSet):
    class Meta:
        model = Department
        fields = {
            'name': ['exact', 'icontains'],
        }


class DoctorFilter(FilterSet):
    class Meta:
        model = Doctor
        fields = {
            'specialty': ['exact'],
            'department': ['exact'],
            'price': ['gt', 'lt'],
            'experience': ['gt', 'lt'],
            'is_active': ['exact'],
        }


class AppointmentFilter(FilterSet):
    class Meta:
        model = Appointment
        fields = {
            'patient': ['exact'],
            'doctor': ['exact'],
            'status': ['exact'],
            'date_time': ['gt', 'lt'],
        }


class MedicalRecordFilter(FilterSet):
    class Meta:
        model = MedicalRecord
        fields = {
            'patient': ['exact'],
            'doctor': ['exact'],
            'diagnosis': ['icontains'],
            'created_at': ['gt', 'lt'],
        }


class FeedbackFilter(FilterSet):
    class Meta:
        model = Feedback
        fields = {
            'doctor': ['exact'],
            'patient': ['exact'],
            'rating': ['gt', 'lt'],
            'is_approved': ['exact'],
        }