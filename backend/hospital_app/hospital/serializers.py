from hospital.models import *
from rest_framework import serializers

#Fetch API Database User
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'first_name', 'last_name','password','role')
        extra_kwargs = {
            'password': {
                'write_only': True
            }
        }

        def create(self, validated_data):
            data = validated_data.copy()

            user = User(**data)
            user.set_password(user.password)
            user.save()
            return user

#Fetch API Database Patient
class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        fields = '__all__'

#Fetch API Database Doctor
class DoctorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Doctor
        fields = '__all__'

#Fetch API Database Medicine
class MedicineSerializer(serializers.ModelSerializer):
    class Meta:
        model = Medicine
        fields = '__all__'

#Fetch API Database Medical Examination History
class MedicalExaminationHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model =  MedicalExaminationHistory
        fields = '__all__'

#Fetch API Database Medical Test Result
class MedicalTestResultSerializer(serializers.ModelSerializer):
    class Meta:
        model = MedicalTestResult
        fields = '__all__'

#Fetch API Database Work Schedule
class WorkScheduleSerializer(serializers.ModelSerializer):
    class Meta:
        model = WorkSchedule
        fields = '__all__'

#Fetch API Database Doctor's appointment
class DoctorAppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = DoctorAppointment
        fields = '__all__'

#Fetch API Database Prescription
class PrescriptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Prescription
        fields = '__all__'

#Fetch API Database EMRecord
class EMRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = EMRecord
        fields = '__all__'

#Fetch API Database Inventory
class InventorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Inventory
        fields = '__all__'

#Fetch API Database Receipt
class ReceiptSerializer(serializers.ModelSerializer):
    class Meta:
        model = Receipt
        fields = '__all__'
