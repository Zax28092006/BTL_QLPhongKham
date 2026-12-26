from django.urls import path, include
from hospital import views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('users', views.UserViewSet)
router.register('patients', views.PatientViewSet)
router.register('doctors', views.DoctorViewSet)
router.register('medicines', views.MedicineViewSet)
router.register('medicalExaminations',views.MedicalExaminationHistoryViewSet)
router.register('medicalTestResults', views.MedicalTestResultViewSet)
router.register('workSchedules', views.WorkScheduleViewSet)
router.register('doctorAppointments', views.DoctorAppointmentViewSet)
router.register('prescriptions', views.PrescriptionViewSet)
router.register('electronicMedicalRecords',views.EMRecordViewSet)
router.register('inventory',views.InventoryViewSet)
router.register('receipts',views.ReceiptViewSet)

urlpatterns = [
    path('', include(router.urls)),
]