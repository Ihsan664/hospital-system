# appointments/serializers.py
from rest_framework import serializers
from .models import Appointment
from patients.serializers import PatientSerializer
from doctors.serializers import DoctorSerializer
from patients.models import Patient
from doctors.models import Doctor

class AppointmentSerializer(serializers.ModelSerializer):
    patient = PatientSerializer(read_only=True)
    patient_id = serializers.PrimaryKeyRelatedField(
        source='patient', queryset=Patient.objects.all(), write_only=True
    )

    doctor = DoctorSerializer(read_only=True)
    doctor_id = serializers.PrimaryKeyRelatedField(
        source='doctor', queryset=Doctor.objects.all(), write_only=True
    )

    class Meta:
        model = Appointment
        fields = [
            'id', 'patient', 'patient_id',
            'doctor', 'doctor_id',
            'date', 'notes', 'status', 'created_at'
        ]
        read_only_fields = ['id', 'created_at']
