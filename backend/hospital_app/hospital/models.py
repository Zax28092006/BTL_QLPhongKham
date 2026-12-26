from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    class Role(models.TextChoices):
        PATIENT = "PATIENT"
        DOCTOR = "DOCTOR"
        ADMIN = "ADMIN"

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.ADMIN,
    )


class Patient(models.Model):
    class HealthStatus(models.TextChoices):
        STABLE = "STABLE"
        MONITORING = "MONITORING"
        ATTENTION = "ATTENTION"

    name = models.CharField(max_length=100)
    age = models.IntegerField(null=True, blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    gender = models.CharField(max_length=100, blank=True)
    phone_number = models.CharField(max_length=100, blank=True)
    job = models.CharField(max_length=100, blank=True)
    address = models.CharField(max_length=100, blank=True)
    cccd = models.CharField(max_length=100, blank=True)
    health_insurance_number = models.CharField(max_length=100, blank=True)
    health_status = models.CharField(
        max_length=30,
        choices=HealthStatus.choices,
        default=HealthStatus.STABLE,
        blank=True,
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True)


class Doctor(models.Model):
    class DoctocSpecificity(models.TextChoices):
        #Khoa Nội
        GENERAL_INTERNAL = "GENERAL_INTERNAL"
        #Khoa Ngoại
        GENERAL_SURGERY = "GENERAL_SURGERY"
        #Khoa Nhi
        PEDIATRICS = "PEDIATRICS"
        #Khoa Sản
        OBSTETRICS_GYNECOLOGY = "OBSTETRICS_GYNECOLOGY"
        #Khoa Tim Mạc
        CARDIOLOGY = "CARDIOLOGY"
        #Khoa Tiêu Hóa
        GASTROENTEROLOGY = "GASTROENTEROLOGY"
        #Khoa Tai - Mũi - Họng
        ENT = "ENT"
        #Khoa Da Liễu
        DERMATOLOGY = "DERMATOLOGY"
        #Khoa Mắt
        OPHTHALMOLOGY = "OPHTHALMOLOGY"
        #Khoa Răng - Hàm - Mặt
        DENTISTRY = "DENTISTRY"
        #Khoa Xương Khớp
        ORTHOPEDICS = "ORTHOPEDICS"
        #Chuan Doan Hinh Anh
        DIAGNOSTIC_IMAGING = "DIAGNOSTIC_IMAGING"

    name = models.CharField(max_length=100)
    speciality = models.CharField(
        max_length=50,
        choices=DoctocSpecificity.choices,
        default=DoctocSpecificity.GENERAL_INTERNAL,
    )
    cccd = models.CharField(max_length=100)

    user = models.ForeignKey(User, on_delete=models.CASCADE,null=True)

#Database thuốc
class Medicine(models.Model):
    medicine_name = models.CharField(max_length = 100)
    out_of_date = models.DateField()
    description = models.CharField(max_length = 100)
    unit = models.CharField(max_length = 100)
    price = models.FloatField(default = 0.0)

    def __str__(self):
        return self.medicine_name

#==============================================DATABASE BỆNH NHÂN==============================================
#Database lịch sử khám bệnh
class MedicalExaminationHistory(models.Model):
    patient = models.ForeignKey(Patient,on_delete=models.CASCADE)
    doctor = models.ForeignKey(Doctor,on_delete=models.CASCADE)
    date = models.DateField()
    reason_for_visit = models.CharField(max_length = 100)

#Database kết quả xét nghiệm
class MedicalTestResult(models.Model):
    patient = models.ForeignKey(Patient,on_delete=models.CASCADE)
    doctor = models.ForeignKey(Doctor,on_delete=models.CASCADE)
    description = models.CharField(max_length = 100)



#==============================================DATABASE BÁC SĨ==============================================
#Database lịch làm việc
class WorkSchedule(models.Model):
    doctor = models.ForeignKey(Doctor,on_delete=models.CASCADE)
    patient = models.ForeignKey(Patient,on_delete=models.CASCADE)
    date = models.DateField()


#==============================================DATABASE BỆNH NHÂN && BÁC SĨ==============================================
#Database lịch hẹn với bác sĩ
class DoctorAppointment(models.Model):
    patient = models.ForeignKey(Patient,on_delete=models.CASCADE)
    doctor = models.ForeignKey(Doctor,on_delete=models.CASCADE)
    date = models.DateField()
    reason_for_visit = models.CharField(max_length = 100)

#Database đơn thuốc
class Prescription(models.Model):
    patient = models.ForeignKey(Patient,on_delete=models.CASCADE)
    doctor = models.ForeignKey(Doctor,on_delete=models.CASCADE)
    medicine = models.ManyToManyField('Medicine')
    #chuẩn đoán
    diagnosis = models.CharField(max_length = 100)
    #lời dặn
    doctor_instructions = models.CharField(max_length = 100)

#Database bệnh án điện tử
class EMRecord(models.Model):
    patient = models.ForeignKey(Patient,on_delete=models.CASCADE)
    doctor = models.ForeignKey(Doctor,on_delete=models.CASCADE)

    #tiền sử bệnh
    previous_sick = models.CharField(max_length = 100)

    #Lý do khám
    reason_for_visit= models.CharField(max_length = 100)

    #Thông tin khám bệnh

    #khám toàn thân
    general_exam =models.CharField(max_length = 100)
    #nhịp đập
    heart_rate = models.IntegerField()
    #nhịp thở
    respiratory_rate = models.IntegerField()
    #nhiệt độ
    temperature = models.FloatField()
    #huyết áp
    blood_pressure = models.FloatField()
    #cân nặng
    weight = models.FloatField()
    #chiều cao
    height = models.FloatField()

    #chuẩn đoán
    diagnosis = models.CharField(max_length=100)

    #TỔNG KẾT
    #Hướng điều trị tiếp theo
    follow_up_plan = models.CharField(max_length = 100)
    #kết quả điều trị
    treatment_results = models.CharField(max_length = 100)
    #tình trạng bệnh nhân sau khi kết thúc điều trị
    status_of_patient_at_the_end_of_treatment = models.CharField(max_length = 100)



#==============================================DATABASE KHO==============================================
class Inventory(models.Model):
    medicine = models.ForeignKey(Medicine,on_delete=models.CASCADE)
    quantity = models.IntegerField()

#==============================================DATABASE HÓA ĐƠN==============================================
class Receipt(models.Model):
    patient = models.ForeignKey(Patient,on_delete=models.CASCADE)
    doctor = models.ForeignKey(Doctor,on_delete=models.CASCADE)
    total_cost = models.FloatField()
    medicine = models.ManyToManyField('Medicine')