# appointments/views.py
from rest_framework import viewsets, permissions
from .models import Appointment
from .serializers import AppointmentSerializer

class AppointmentPermission(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        # Admin can do everything
        if request.user.is_staff:
            return True
        # doctor -> can manage appointments for which obj.doctor.user == request.user
        if hasattr(request.user, 'doctor_profile') and obj.doctor.user == request.user:
            return True
        # patient -> can view/manage own appointments
        if hasattr(request.user, 'patient_profile') and obj.patient.user == request.user:
            return True
        return False

class AppointmentViewSet(viewsets.ModelViewSet):
    serializer_class = AppointmentSerializer
    permission_classes = [permissions.IsAuthenticated, AppointmentPermission]

    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            return Appointment.objects.all()
        if hasattr(user, 'doctor_profile'):
            return Appointment.objects.filter(doctor__user=user)
        if hasattr(user, 'patient_profile'):
            return Appointment.objects.filter(patient__user=user)
        return Appointment.objects.none()
