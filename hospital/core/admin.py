from django.contrib import admin
from modeltranslation.admin import TranslationAdmin, TranslationInlineModelAdmin
import nested_admin

from .models import (
    User,
    PatientProfile,
    Department,
    Doctor,
    Appointment,
    MedicalRecord,
    Feedback,
)


@admin.register(User, Feedback,Doctor)
class UserAdmin(TranslationAdmin):

    class Media:
        js = (
            "http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js",
            "http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js",
            "modeltranslation/js/tabbed_translation_fields.js",
        )
        css = {"screen": ("modeltranslation/css/tabbed_translation_fields.css",)}


class PatientProfileInline(
    nested_admin.NestedTabularInline, TranslationInlineModelAdmin
):
    model = PatientProfile
    extra = 1


class DoctorInline(nested_admin.NestedTabularInline, TranslationInlineModelAdmin):
    model = Doctor
    extra = 1


@admin.register(Department)
class DepartmentAdmin(nested_admin.NestedModelAdmin, TranslationAdmin):
    inlines = [DoctorInline]

    class Media:
        js = (
            "http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js",
            "http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js",
            "modeltranslation/js/tabbed_translation_fields.js",
        )
        css = {"screen": ("modeltranslation/css/tabbed_translation_fields.css",)}


# @admin.register(Doctor)
# class DoctorAdmin(nested_admin.NestedModelAdmin, TranslationAdmin):

#     class Media:
#         js = (
#             "http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js",
#             "http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js",
#             "modeltranslation/js/tabbed_translation_fields.js",
#         )
#         css = {"screen": ("modeltranslation/css/tabbed_translation_fields.css",)}


class MedicalRecordInline(
    nested_admin.NestedTabularInline, TranslationInlineModelAdmin
):
    model = MedicalRecord
    extra = 1


@admin.register(Appointment)
class AppointmentAdmin(nested_admin.NestedModelAdmin, TranslationAdmin):
    inlines = [MedicalRecordInline]
    
    class Media:
        js = (
            "http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js",
            "http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js",
            "modeltranslation/js/tabbed_translation_fields.js",
        )
        css = {"screen": ("modeltranslation/css/tabbed_translation_fields.css",)}

# @admin.register(Feedback)
# class FeedbackAdmin(nested_admin.NestedModelAdmin, TranslationAdmin):

#     class Media:
#         js = (
#             "http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js",
#             "http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js",
#             "modeltranslation/js/tabbed_translation_fields.js",
#         )
#         css = {"screen": ("modeltranslation/css/tabbed_translation_fields.css",)}
