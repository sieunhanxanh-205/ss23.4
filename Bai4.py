import random
import string
import datetime
import colorama
from colorama import Fore, Style

colorama.init(autoreset=True)

student_records = [
    {
        "student_id": "SV001",
        "name": "   nguyen   van   A  ",
        "scores": [8.5, 7.0, 9.0]
    },    
    {
        "student_id": "SV002",
        "name": "tran thi B",
        "scores": [4.0, 5.5, 5.0]
    },
    {
        "student_id": "SV003",
        "name": "le van C",
        "scores": [9.5, 9.0, 8.5]
    }
] 

def calculate_average(scores):
    if not scores:
        return 0.0
    
    valid_scores = []
    for s in scores:
        if isinstance(s, (int, float)):
            valid_scores.append(s)
            
    if not valid_scores:
        return 0.0
        
    return sum(valid_scores) / len(valid_scores)

def classify_student(average):
    if average >= 8.0:
        return "Gioi"
    elif average >= 6.5:
        return "Kha"
    elif average >= 5.0:
        return "Trung binh"
    else:
        return "Yeu"

def display_student_scores(records):
    print("--- DANH SACH DIEM SINH VIEN ---")
    if not records:
        print("He thong chua co du lieu sinh vien.")
        return
        
    for index, student in enumerate(records, start=1):
        name = student["name"]
        scores = student["scores"]
        avg = calculate_average(scores)
        classification = classify_student(avg)
        print(f"{index}. [{student['student_id']}] {name:<15} | Diem: {str(scores):<15} | DTB: {avg:.2f} - {classification}")
    print("-" * 33)

def normalize_student_names(records):
    print("--- CHUAN HOA TEN SINH VIEN ---")
    if not records:
        print("He thong chua co du lieu sinh vien.")
        return
        
    for student in records:
        raw_name = student["name"]
        words = raw_name.split()
        normalized_name = " ".join([word.capitalize() for word in words])
        student["name"] = normalized_name
        print(f"{student['student_id']}: {student['name']}")
    print(">> Da chuan hoa toan bo ten sinh vien.")

def generate_assignment_code():
    print("--- SINH MA BAI TAP ---")
    characters = string.ascii_uppercase + string.digits
    random_code = "".join(random.choices(characters, k=4))
    full_code = f"PY-{random_code}"
    print(f"Ma bai tap cua ban la: {full_code}")

def export_learning_report(records):
    print("--- XUAT BAO CAO HOC TẬP ---")
    if not records:
        print("He thong chua co du lieu sinh vien.")
        return
        
    total_students = len(records)
    passed_students = 0
    failed_students = 0
    
    for student in records:
        avg = calculate_average(student["scores"])
        if avg >= 5.0:
            passed_students += 1
        else:
            failed_students += 1
            
    print(f"Tong so sinh vien: {total_students}")
    print(f"So sinh vien dat yeu cau: {passed_students}")
    print(f"So sinh vien can cai thien: {failed_students}")
    
    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    with open("learning_report.txt", "w", encoding="utf-8") as f:
        f.write("===== BAO CAO HOC TAP RIKKEI ACADEMY =====\n")
        f.write(f"Thoi gian tao: {current_time}\n")
        f.write(f"Tong so sinh vien: {total_students}\n")
        f.write(f"So sinh vien dat yeu cau (DTB >= 5.0): {passed_students}\n")
        f.write(f"So sinh vien can cai thien (DTB < 5.0): {failed_students}\n")
        f.write("==========================================\n")
        
    print(Fore.GREEN + ">> Da xuat bao cao ra file learning_report.txt" + Style.RESET_ALL)

def main():
    while True:
        print("\n===== HE THONG TIEN ICH HOC TAP RIKKEI ACADEMY =====")
        print("1. Xem danh sach sinh vien va diem trung binh")
        print("2. Chuan hoa ten sinh vien")
        print("3. Sinh ma bai tap ngau nhien")
        print("4. Xuat bao cao hoc tap")
        print("5. Thoat chuong trinh")
        print("====================================================")
        
        choice = input("Chon chuc nang (1-5): ").strip()
        
        if choice == "1":
            display_student_scores(student_records)
        elif choice == "2":
            normalize_student_names(student_records)
        elif choice == "3":
            generate_assignment_code()
        elif choice == "4":
            export_learning_report(student_records)
        elif choice == "5":
            print("Cam on ban da su dung he thong!")
            break
        else:
            print("Chuc nang khong hop le. Vui long chon tu 1 den 5.")

if __name__ == "__main__":
    main()