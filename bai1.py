raw_registers = [
    {"name": "  Nguyen Van An  ", "email": "an.nguyen@gmail.com", "phone": "0987654321"},
    {"name": "Tran Thi Bich", "email": "bich_gmail.com", "phone": "0912345678"},
    {"name": "Le Hoang Cuong", "email": "cuong@rikkei.edu.vn", "phone": "0123456789"},
    {"name": "  Pham Minh Dung ", "email": "dung@gmail.com  ", "phone": "0355667788"}
]

orders = [
    {"id": "DH01", "total": "12500000", "discount_code": "VIP10", "is_vip": True},
    {"id": "DH02", "total": "450000", "discount_code": "INVALID", "is_vip": False},
    {"id": "DH03", "total": "ABC_ERROR", "discount_code": "", "is_vip": False},
    {"id": "DH04", "total": "8500000", "discount_code": "VIP20", "is_vip": True}
]

def validate_registration_input(name, email, phone):
    name = name.strip()
    email = email.strip().lower()
    phone = phone.strip()
    if "@" not in email:
        return name, email, phone, False, "Thiếu '@'"
    valid_prefixes = ("03", "05", "07", "08", "09")
    if len(phone) != 10 or not phone.isdigit():
        return name, email, phone, False, "SĐT không hợp lệ"
    if not phone.startswith(valid_prefixes):
        return name, email, phone, False, "Sai đầu số VN"
    return name, email, phone, True, ""

print("BÁO CÁO CHUẨN HÓA & VALIDATE THÔNG TIN ĐĂNG KÝ")

for index, student in enumerate(raw_registers, start=1):
    name, email, phone, valid, reason = validate_registration_input(student["name"],student["email"],student["phone"])
    if valid:
        print(f"[{index}] {name} | Email: {email} | SĐT: {phone} -> Trạng thái: HỢP LỆ")
    else:
        print(f"[{index}] {name} | Email: {email} | SĐT: {phone} -> Trạng thái: KHÔNG HỢP LỆ ({reason})")
print()

def safe_process_invoice(order_id, raw_total, discount_code, is_vip):
    try:
        total = float(raw_total)
        discount = 0
        if is_vip:
            if discount_code == "VIP10":
                discount = total * 0.10
            elif discount_code == "VIP20":
                discount = total * 0.20
        amount_after_discount = total - discount
        vat = amount_after_discount * 0.10
        final_total = amount_after_discount + vat
        if final_total >= 10000000:
            category = "HÓA ĐƠN LỚN (VIP)"
        else:
            category = "HÓA ĐƠN THƯỜNG"
        if discount > 0:
            print(f"[{order_id}] Tiền hàng: {total:,.0f} | CK ({discount_code}): {discount:,.0f} | VAT 10%: {vat:,.0f} -> Tổng: {final_total:,.0f} VNĐ [{category}]")
        else:
            print(f"[{order_id}] Tiền hàng: {total:,.0f} | CK: 0 | VAT 10%: {vat:,.0f} -> Tổng: {final_total:,.0f} VNĐ [{category}]")
    except ValueError:
        print(f"Xử lý lỗi [{order_id}]: Số tiền '{raw_total}' không hợp lệ! Bỏ qua đơn hàng.")
print("BÁO CÁO XỬ LÝ HÓA ĐƠN AN TOÀN (TRY-EXCEPT & VAT)")
for order in orders:
    safe_process_invoice(order["id"],order["total"],order["discount_code"],order["is_vip"])