from django.db import transaction
from hospital.models import Doctor, Patient, User



def create_doctor(username, password, email, name, speciality, cccd):
    if User.objects.filter(username=username).exists():
        print(f"Bỏ qua Doctor '{username}' vì username đã tồn tại.")
        return None

    with transaction.atomic():
        user = User.objects.create_user(
            username=username,
            password=password,
            email=email,
            role=User.Role.DOCTOR,
        )
        doctor = Doctor.objects.create(
            user=user,
            name=name,
            speciality=speciality,
            cccd=cccd,
        )
    print(f"Tạo Doctor thành công: ID={doctor.id}, username={user.username}, name={doctor.name}")
    return doctor


def create_patient(
    username,
    password,
    email,
    name,
    age=None,
    date_of_birth=None,
    gender="",
    phone_number="",
    job="",
    address="",
    cccd="",
    health_insurance="",
):
    if User.objects.filter(username=username).exists():
        print(f"Bỏ qua Patient '{username}' vì username đã tồn tại.")
        return None

    with transaction.atomic():
        user = User.objects.create_user(
            username=username,
            password=password,
            email=email,
            role=User.Role.PATIENT,
        )
        patient = Patient.objects.create(
            user=user,
            name=name,
            age=age,
            date_of_birth=date_of_birth,
            gender=gender,
            phone_number=phone_number,
            job=job,
            address=address,
            cccd=cccd,
            health_insurance=health_insurance,
        )
    print(f"Tạo Patient thành công: ID={patient.id}, username={user.username}, name={patient.name}")
    return patient


create_doctor("doctor_nam", "Password123!", "nam.doctor@example.com", "BS. Le Hoang Nam", "Noi tong quat", "079085001101")
create_doctor("doctor_ha", "Password123!", "ha.doctor@example.com", "BS. Pham Thu Ha", "Tai Mui Hong", "079188001102")
create_doctor("doctor_minh", "Password123!", "minh.doctor@example.com", "BS. Tran Duc Minh", "Da lieu", "079182001103")

create_patient("patient_an", "Password123!", "an.patient@example.com", "Nguyen Van An", 26, "2000-03-15", "Nam", "0901112233", "Lap trinh vien", "Quan 7, TP.HCM", "079200002201", "DN4797900002201")
create_patient("patient_binh", "Password123!", "binh.patient@example.com", "Tran Thi Binh", 31, "1995-08-20", "Nu", "0912223344", "Giao vien", "TP. Thu Duc, TP.HCM", "079195002202", "HS4797900002202")
create_patient("patient_chi", "Password123!", "chi.patient@example.com", "Le Minh Chi", 42, "1984-12-05", "Nu", "0983334455", "Kinh doanh", "Quan 1, TP.HCM", "079184002203", "GD4797900002203")