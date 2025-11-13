from rest_framework import permissions


class IsAdmin(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.role == "admin"


class IsDoctor(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.role == "doctor"


class IsPatient(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.role == "patient"


class CanCreateDoctor(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.role == "admin"


class IsDoctorOwner(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return request.user == obj.user


class CanCreateAppointment(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.role == "patient"


class IsAppointmentPatient(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return request.user == obj.patient


class IsAppointmentDoctor(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return request.user == obj.doctor.user


class CanCreateMedicalRecord(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.role == "doctor"


class IsMedicalRecordDoctor(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return request.user == obj.doctor.user


class IsMedicalRecordPatient(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return request.user == obj.patient


class CanCreateFeedback(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.role == "patient"


class IsFeedbackOwner(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return request.user == obj.patient
