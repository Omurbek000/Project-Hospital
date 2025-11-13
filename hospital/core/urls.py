from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()


router.register('users', views.UserViewSet)
router.register('patient-profiles', views.PatientProfileViewSet)
router.register('departments', views.DepartmentViewSet)
router.register('doctors', views.DoctorViewSet)
router.register('appointments', views.AppointmentViewSet)
router.register('medical-records', views.MedicalRecordViewSet)
router.register('feedback', views.FeedbackViewSet)

urlpatterns = [
    path('', include(router.urls)),
    
    path('departmentslist/', views.DepartmentListAPIView.as_view(), name='departmentslis'),
    path('doctorslist/', views.DoctorListAPIView.as_view(), name='doctorslist'),
    path('feedbacklist/', views.FeedbackListAPIView.as_view(), name='feedbacklist'),
    
    path('register/', views.UserRegistrationAPIView.as_view(), name='register'),
    path('profile/', views.UserProfileAPIView.as_view(), name='profile'),
    
    path('appointments/create/', views.AppointmentCreateAPIView.as_view(), name='appointment-create'),
    path('medical-records/create/', views.MedicalRecordCreateAPIView.as_view(), name='medical-record-create'),
    path('feedback/create/', views.FeedbackCreateAPIView.as_view(), name='feedback-create'),
]