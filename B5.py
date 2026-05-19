
full_name = input("Nhập họ và tên bệnh nhân (Ví dụ: Nguyễn Văn A): ")
age = int(input("Nhập tuổi bệnh nhân (Ví dụ: 25): "))
oxygen_level = int(input("Nhập nồng độ oxy trong máu SpO2 (%) (Ví dụ: 97): "))
pulse_rate = int(input("Nhập nhịp tim (nhịp/phút) (Ví dụ: 80): "))
insurance_card = input("Bạn có thẻ BHYT không? (Vui lòng chỉ gõ 'yes' hoặc 'no'): ")

if oxygen_level < 90 or pulse_rate > 120:
    triage_status = " BÁO ĐỘNG ĐỎ (Cấp cứu khẩn)"
elif 90 <= oxygen_level <= 95 or 100 <= pulse_rate <= 120:
    triage_status = " BÁO ĐỘNG VÀNG (Theo dõi sát)"
else:
    triage_status = " XANH (Khám thường)"

basic_fee = 500000
if age < 6 or age >= 80:
    fee_amount = 0
elif insurance_card.lower() == "yes":
    fee_amount = basic_fee // 2
else:
    fee_amount = basic_fee

print("📋 PHIẾU KHÁM BỆNH ĐIỆN TỬ")
print(f"- Họ và tên bệnh nhân : {full_name}")
print(f"- Tuổi                : {age}")
print(f"- SpO2                : {oxygen_level}%")
print(f"- Nhịp tim            : {pulse_rate} nhịp/phút")
print(f"- Phân luồng y khoa   : {triage_status}")
print(f"- Viện phí tạm ứng    : {fee_amount:,} VNĐ")
