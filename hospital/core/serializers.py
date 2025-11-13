from rest_framework import serializers
from .models import (
    User,
    PatientProfile,
    Department,
    Doctor,
    Appointment,
    MedicalRecord,
    Feedback,
)



class UserSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "first_name", "last_name"]


class UserListSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email", "role"]


class UserDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            "id",
            "username",
            "email",
            "role",
            "phone_number",
            "profile_picture",
            "created_at",
        ]


class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = [
            "username",
            "email",
            "password",
            "first_name",
            "last_name",
            "role",
            "phone_number",
        ]

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user


class UserUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["first_name", "last_name", "phone_number", "profile_picture"]


class PatientListSerializer(serializers.ModelSerializer):
    user = UserSimpleSerializer(read_only=True)

    class Meta:
        model = PatientProfile
        fields = ["id", "user", "blood_type"]


class PatientDetailSerializer(serializers.ModelSerializer):
    user = UserListSerializer(read_only=True)

    class Meta:
        model = PatientProfile
        fields = ["id", "user", "blood_type", "date_of_birth", "address", "email"]


class PatientProfileCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = PatientProfile
        fields = ["blood_type", "date_of_birth", "address"]


class DepartmentListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = ["id", "name"]


class DepartmentDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = ["id", "name", "description", "created_at"]


class DepartmentCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = ["name", "description"]


class DoctorListSerializer(serializers.ModelSerializer):
    user = UserSimpleSerializer(read_only=True)
    department = DepartmentListSerializer(read_only=True)

    class Meta:
        model = Doctor
        fields = ["id", "user", "specialty", "department", "price"]


class DoctorDetailSerializer(serializers.ModelSerializer):
    user = UserListSerializer(read_only=True)
    department = DepartmentDetailSerializer(read_only=True)

    class Meta:
        model = Doctor
        fields = [
            "id",
            "user",
            "specialty",
            "department",
            "shift_start",
            "shift_end",
            "price",
            "bio",
            "experience",
            "is_active",
            "created_at",
        ]


class DoctorCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Doctor
        fields = [
            "user",
            "specialty",
            "department",
            "shift_start",
            "shift_end",
            "price",
            "bio",
            "experience",
        ]


class AppointmentListSerializer(serializers.ModelSerializer):
    patient = UserSimpleSerializer(read_only=True)
    doctor = DoctorListSerializer(read_only=True)

    class Meta:
        model = Appointment
        fields = ["id", "patient", "doctor", "date_time", "status"]


class AppointmentDetailSerializer(serializers.ModelSerializer):
    patient = UserDetailSerializer(read_only=True)
    doctor = DoctorDetailSerializer(read_only=True)

    class Meta:
        model = Appointment
        fields = [
            "id",
            "patient",
            "doctor",
            "date_time",
            "status",
            "symptoms",
            "notes",
            "created_at",
        ]


class AppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = ["patient", "doctor", "date_time", "symptoms", "notes"]


class MedicalRecordListSerializer(serializers.ModelSerializer):
    patient = UserSimpleSerializer(read_only=True)
    doctor = DoctorListSerializer(read_only=True)

    class Meta:
        model = MedicalRecord
        fields = ["id", "patient", "doctor", "diagnosis", "created_at"]


class MedicalRecordDetailSerializer(serializers.ModelSerializer):
    patient = UserDetailSerializer(read_only=True)
    doctor = DoctorDetailSerializer(read_only=True)
    appointment = AppointmentListSerializer(read_only=True)

    class Meta:
        model = MedicalRecord
        fields = [
            "id",
            "patient",
            "doctor",
            "appointment",
            "diagnosis",
            "treatment",
            "prescribed_medication",
            "symptoms",
            "recommendations",
            "created_at",
        ]


class MedicalRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = MedicalRecord
        fields = [
            "patient",
            "doctor",
            "appointment",
            "diagnosis",
            "treatment",
            "prescribed_medication",
            "symptoms",
            "recommendations",
        ]


class FeedbackListSerializer(serializers.ModelSerializer):
    doctor = DoctorListSerializer(read_only=True)
    patient = UserSimpleSerializer(read_only=True)

    class Meta:
        model = Feedback
        fields = ["id", "doctor", "patient", "rating", "comment"]


class FeedbackDetailSerializer(serializers.ModelSerializer):
    doctor = DoctorDetailSerializer(read_only=True)
    patient = UserDetailSerializer(read_only=True)

    class Meta:
        model = Feedback
        fields = [
            "id",
            "doctor",
            "patient",
            "rating",
            "comment",
            "is_approved",
            "created_at",
        ]


class FeedbackSerializer(serializers.ModelSerializer):
    class Meta:
        model = Feedback
        fields = ["doctor", "rating", "comment"]
