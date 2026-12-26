echo "=== Cài đặt thư viện từ requirements.txt ==="
pip install -r requirements.txt

echo "=== Thực thi migrate cơ sở dữ liệu ==="
python manage.py makemigrations
python manage.py migrate

echo "=== Tạo superuser ==="
export DJANGO_SUPERUSER_USERNAME=admin
export DJANGO_SUPERUSER_EMAIL=admin@example.com
export DJANGO_SUPERUSER_PASSWORD=Admin@123

python manage.py createsuperuser --no-input || echo "SuperUser đã tồn tại!"

echo "=== Chèn dữ liệu mẫu ==="
python manage.py shell <<EOF
from datetime import date
from hospital.models import (
    User,
    Patient,
    Doctor,
    Medicine,
    MedicalExaminationHistory,
    MedicalTestResult,
    WorkSchedule,
    DoctorAppointment,
    Prescription,
    EMResult,
    Inventory,
    Receipt,
)

u_doc1, _ = User.objects.get_or_create(
    username="doctor1",
    defaults={
        "email": "doctor1@example.com",
        "first_name": "Nam",
        "last_name": "Le",
        "role": User.Role.DOCTOR,
    },
)
u_doc1.set_password("123456")
u_doc1.save()

u_doc2, _ = User.objects.get_or_create(
    username="doctor2",
    defaults={
        "email": "doctor2@example.com",
        "first_name": "Ha",
        "last_name": "Pham",
        "role": User.Role.DOCTOR,
    },
)
u_doc2.set_password("123456")
u_doc2.save()

d1, _ = Doctor.objects.get_or_create(
    cccd="079085001101",
    defaults={
        "name": "BS. Le Hoang Nam",
        "speciality": Doctor.DoctocSpecificity.GENERAL_INTERNAL,
        "user": u_doc1,
    },
)
d2, _ = Doctor.objects.get_or_create(
    cccd="079188001102",
    defaults={
        "name": "BS. Pham Thu Ha",
        "speciality": Doctor.DoctocSpecificity.ENT,
        "user": u_doc2,
    },
)

u_pat1, _ = User.objects.get_or_create(
    username="patient1",
    defaults={
        "email": "patient1@example.com",
        "first_name": "An",
        "last_name": "Nguyen",
        "role": User.Role.PATIENT,
    },
)
u_pat1.set_password("123456")
u_pat1.save()

u_pat2, _ = User.objects.get_or_create(
    username="patient2",
    defaults={
        "email": "patient2@example.com",
        "first_name": "Binh",
        "last_name": "Tran",
        "role": User.Role.PATIENT,
    },
)
u_pat2.set_password("123456")
u_pat2.save()

p1, _ = Patient.objects.get_or_create(
    cccd="079200002201",
    defaults={
        "name": "Nguyen Van An",
        "age": 26,
        "date_of_birth": date(2000, 3, 15),
        "gender": "Nam",
        "phone_number": "0901112233",
        "job": "Lap trinh vien",
        "address": "TP.HCM",
        "health_insurance": "DN4797900002201",
        "health_status": Patient.HealthStatus.STABLE,
        "user": u_pat1,
    },
)
p2, _ = Patient.objects.get_or_create(
    cccd="079195002202",
    defaults={
        "name": "Tran Thi Binh",
        "age": 31,
        "date_of_birth": date(1995, 8, 20),
        "gender": "Nu",
        "phone_number": "0912223344",
        "job": "Giao vien",
        "address": "TP.HCM",
        "health_insurance": "HS4797900002202",
        "health_status": Patient.HealthStatus.MONITORING,
        "user": u_pat2,
    },
)

m1, _ = Medicine.objects.get_or_create(
    medicine_name="Paracetamol 500mg",
    defaults={
        "out_of_date": date(2027, 12, 31),
        "description": "Ha sot, giam dau",
        "unit": "Vien",
    },
)
m2, _ = Medicine.objects.get_or_create(
    medicine_name="Amoxicillin 500mg",
    defaults={
        "out_of_date": date(2027, 10, 15),
        "description": "Khang sinh",
        "unit": "Vien",
    },
)

Inventory.objects.get_or_create(medicine=m1, defaults={"quantity": 200})
Inventory.objects.get_or_create(medicine=m2, defaults={"quantity": 150})

WorkSchedule.objects.get_or_create(doctor=d1, patient=p1, date=date(2026, 12, 16))
WorkSchedule.objects.get_or_create(doctor=d2, patient=p2, date=date(2026, 12, 17))

DoctorAppointment.objects.get_or_create(
    patient=p1,
    doctor=d1,
    date=date(2026, 12, 16),
    defaults={"reason_for_visit": "Kham sot va dau hong"},
)
MedicalExaminationHistory.objects.get_or_create(
    patient=p1,
    doctor=d1,
    date=date(2026, 12, 10),
    defaults={"reason_for_visit": "Kham tong quat"},
)
MedicalTestResult.objects.get_or_create(
    patient=p1,
    doctor=d1,
    description="Cong thuc mau binh thuong",
)

pres = Prescription.objects.create(
    patient=p1,
    doctor=d1,
    diagnosis="Viem hong cap nhe",
    doctor_instructions="Uong sau an, nghi ngoi du",
)
pres.medicine.add(m1, m2)

EMResult.objects.create(
    patient=p1,
    doctor=d1,
    previous_sick="Khong co",
    reason_for_visit="Sot nhe 2 ngay",
    general_exam="Tinh tao, tiep xuc tot",
    heart_rate=78,
    respiratory_rate=18,
    temperature=37.2,
    blood_pressure=120.0,
    weight=65.0,
    height=172.0,
    diagnosis="Viem hong cap nhe",
    follow_up_plan="Tai kham sau 3 ngay neu con sot",
    treatment_results="Tien trien tot",
    status_of_patient_at_the_end_of_treatment="On dinh",
)

receipt = Receipt.objects.create(
    patient=p1,
    doctor=d1,
    total_cost=120000.0,
)
receipt.medicine.add(m1, m2)

print("Chèn dữ liệu mẫu thành công!")
EOF

echo "=== Chạy server Django ==="
python manage.py runserver