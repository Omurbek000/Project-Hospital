from modeltranslation.translator import register, TranslationOptions
from .models import User, PatientProfile, Department, Doctor, Appointment, MedicalRecord, Feedback


@register(User)
class UserTranslationOptions(TranslationOptions):
    fields = ("first_name", "last_name",)


@register(PatientProfile)
class PatientProfileTranslationOptions(TranslationOptions):
    fields = ("address",)


@register(Department)
class DepartmentTranslationOptions(TranslationOptions):
    fields = ("name", "description",)


@register(Doctor)
class DoctorTranslationOptions(TranslationOptions):
    fields = ("specialty", "bio", "experience",)


@register(Appointment)
class AppointmentTranslationOptions(TranslationOptions):
    fields = ("symptoms", "notes",)


@register(MedicalRecord)
class MedicalRecordTranslationOptions(TranslationOptions):
    fields = ("diagnosis", "treatment", "prescribed_medication", "symptoms", "recommendations",)


@register(Feedback)
class FeedbackTranslationOptions(TranslationOptions):
    fields = ("comment",)
