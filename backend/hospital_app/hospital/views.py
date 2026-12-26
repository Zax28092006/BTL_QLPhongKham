from rest_framework import viewsets, generics, filters, parsers, permissions, status
from hospital.models import *
from hospital import serializers


class UserViewSet(viewsets.ViewSet,generics.ListAPIView):
    queryset = User.objects.filter(is_active=True)
    serializer_class = serializers.UserSerializer

class PatientViewSet(viewsets.ViewSet):
    queryset = Patient.objects.all()
    serializer_class = serializers.PatientSerializer

class DoctorViewSet(viewsets.ViewSet):
    queryset = Doctor.objects.all()
    serializer_class = serializers.DoctorSerializer

class MedicineViewSet(viewsets.ViewSet):
    queryset = Medicine.objects.all()
    serializer_class = serializers.MedicineSerializer

class MedicalExaminationHistoryViewSet(viewsets.ViewSet):
    queryset = MedicalExaminationHistory.objects.all()
    serializer_class = serializers.MedicalExaminationHistorySerializer

class MedicalTestResultViewSet(viewsets.ViewSet):
    queryset = MedicalTestResult.objects.all()
    serializer_class = serializers.MedicalTestResultSerializer

class WorkScheduleViewSet(viewsets.ViewSet):
    queryset = WorkSchedule.objects.all()
    serializer_class = serializers.WorkScheduleSerializer

class DoctorAppointmentViewSet(viewsets.ViewSet):
    queryset = DoctorAppointment.objects.all()
    serializer_class = serializers.DoctorAppointmentSerializer

class PrescriptionViewSet(viewsets.ViewSet):
    queryset = Prescription.objects.all()
    serializer_class = serializers.PrescriptionSerializer

class EMRecordViewSet(viewsets.ViewSet):
    queryset = EMRecord.objects.all()
    serializer_class = serializers.EMRecordSerializer

class InventoryViewSet(viewsets.ViewSet):
    queryset = Inventory.objects.all()
    serializer_class = serializers.InventorySerializer

class ReceiptViewSet(viewsets.ViewSet):
    queryset = Receipt.objects.all()
    serializer_class = serializers.ReceiptSerializer