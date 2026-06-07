from datetime import datetime

patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]

def find_patient_index(patient_id):
    patient_id = patient_id.strip().upper()
    for i in range(len(patient_records)):
        if patient_records[i].startswith(patient_id + "-"):
            return i
    return -1

def display_records():
    if len(patient_records) == 0:
        print("Hệ thống hiện chưa có hồ sơ nào.")
        return
    print("--- DANH SÁCH BỆNH NHÂN ---")
    for i in range(len(patient_records)):
        data = patient_records[i].split("-")
        print(f"{i+1}. [{data[0]}] {data[1]} | Năm sinh: {data[2]} | Chẩn đoán: {data[3]}")

def add_patient():
    print("--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")
    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()
    if find_patient_index(patient_id) != -1:
        print("Mã bệnh nhân đã tồn tại!")
        return
    patient_name = input("Nhập tên bệnh nhân: ").strip().replace("-", " ").title()
    while True:
        birth_year = input("Nhập năm sinh: ").strip()
        current_year = datetime.now().year
        if birth_year.isdigit() and 1900 <= int(birth_year) <= current_year:
            break
        print("Năm sinh không hợp lệ, vui lòng nhập lại!")
    diagnosis = input("Nhập chẩn đoán: ").strip().replace("-", " ").capitalize()
    new_record = "-".join([patient_id, patient_name, birth_year, diagnosis])
    patient_records.append(new_record)
    print("Thêm hồ sơ bệnh nhân thành công!")

def update_diagnosis():
    print("--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")
    patient_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()
    index = find_patient_index(patient_id)
    if index == -1:
        print(f"Không tìm thấy bệnh nhân mang mã {patient_id}!")
        return
    data = patient_records[index].split("-")
    print("Tìm thấy bệnh nhân:", data[1])
    print("Chẩn đoán hiện tại:", data[3])
    diagnosis = input("Nhập chẩn đoán mới: ").strip().replace("-", " ").capitalize()
    data[3] = diagnosis
    patient_records[index] = "-".join(data)
    print("Cập nhật chẩn đoán thành công!")

def generate_age_report():
    current_year = datetime.now().year
    tre_em = 0
    truong_thanh = 0
    nguoi_gia = 0
    for record in patient_records:
        data = record.split("-")
        age = current_year - int(data[2])
        if age < 16:
            tre_em += 1
        elif age <= 60:
            truong_thanh += 1
        else:
            nguoi_gia += 1
    print("--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")
    print("Trẻ em:", tre_em, "bệnh nhân")
    print("Trưởng thành:", truong_thanh, "bệnh nhân")
    print("Người cao tuổi:", nguoi_gia, "bệnh nhân")
    print("--------------------------------------")

while True:
    print("""
===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====
1. Xem danh sách hồ sơ bệnh án
2. Thêm hồ sơ bệnh nhân mới
3. Cập nhật chẩn đoán theo Mã BN
4. Báo cáo phân loại theo độ tuổi
5. Thoát chương trình
==================================================
""")
    choice = int(input("Chọn chức năng (1-5): "))
    match choice:
        case 1:
            display_records()
        case 2:
            add_patient()
        case 3:
            update_diagnosis()
        case 4:
            generate_age_report()
        case 5:
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break
        case _:
            print("Lựa chọn không hợp lệ!")