ticket = [
    {"id":"TK001","document":"Khong dang nhap duoc app","name":"Nguyen Van A","time_process":30,"real_time":45}
]

def classify_sla(t):
    diff = t["real_time"] - t["time_process"]
    if diff < 0:
        return "Hoàn Hảo"
    elif diff == 0:
        return "Đạt Chuẩn"
    elif 1 < diff < 20:
        return "Cảnh Báo"
    else:
        return "Nghiêm trọng"

def list_ticket(tickets):
    print("-------- TICKET ----------")
    print("Mã TK | Nội Dung Sự Cố | Khách hàng | TG Cam Kết | TG Thực Tế | Chênh Lệch | Trạng Thái SLA")
    for t in tickets:
        diff = t["real_time"] - t["time_process"]
        report = classify_sla(t)
        print(f"{t['id']} | {t['document']} | {t['name']} | {t['time_process']} | {t['real_time']} | {diff} | {report}")

def add_list(tickets):
    code = input("Nhập ID mới: ").strip().upper()
    if not code:
        print("Không Được để rỗng")
        return
    for t in tickets:
        if t["id"] == code:
            print("Mã đã tồn tại!")
            return
    new_name = input("Nhập tên khách hàng: ").strip().title()
    if not new_name:
        print("Không được để trống")
        return
    new_document = input("Nhập Lỗi : ").strip()
    if not new_document:
        print("Lỗi không được để trống!")
        return
    try:
        new_time_process = int(input("Nhập thời gian xử lý: ").strip())
        new_real_time = int(input("Nhập thời gian thực tế: ").strip())
    except ValueError:
        print("Lỗi Định Dạng!")
        return
    new_ticket = {
        "id": code,
        "document": new_document,
        "name": new_name,
        "time_process": new_time_process,
        "real_time": new_real_time
    }
    tickets.append(new_ticket)
    print(f" Đã thêm ticket {code} thành công!")
def update_ticket(tickets):
    code = input("Nhập Id muốn thay đổi: ").strip().upper()
    if not code:
        print("Không Được Bỏ Trống!")
        return
    for t in tickets:
        if t["id"] == code:
            try:
                re_document = input("Nhập lại nội dung sự cố: ").strip()
                re_time_process = int(input("Nhập lại thời gian xử lý cam kết: ").strip())
                re_real_time = int(input("Nhập lại thời gian thực tế: ").strip())
            except ValueError:
                print("Lỗi định dạng")
                return
            t["document"] = re_document
            t["time_process"] = re_time_process
            t["real_time"] = re_real_time
            print(f"Đã cập nhật ticket {code}")
            return
    print("Không tìm thấy ticket!")

# 4. Xóa ticket
def delete_ticket(tickets):
    code = input("Nhập Id muốn xóa: ").strip().upper()
    if not code:
        print("Không Được Bỏ Trống!")
        return
    for t in tickets:
        if t["id"] == code:
            choose = input("Bạn thực sự muốn xóa chứ (y/n): ").strip().lower()
            if choose == "y":
                tickets.remove(t)
                print(f" Đã xóa ticket {code}")
            else:
                print(" Hủy thao tác xóa.")
            return
    print(" Không tìm thấy ticket!")
def search_ticket(tickets):
    key = input("Nhập ID hoặc tên khách hàng: ").strip().title()
    found = False
    for t in tickets:
        if key == t["id"] or key in t["name"].title():
            diff = t["real_time"] - t["time_process"]
            report = classify_sla(t)
            print(f"{t['id']} | {t['document']} | {t['name']} | {t['time_process']} | {t['real_time']} | {diff} | {report}")
            found = True
    if not found:
        print(" Không tìm thấy ticket!")
def statistical_ticket(tickets):
    print("--- Thống kê chất lượng dịch vụ ---")
    stats = {"Hoàn Hảo":0,"Đạt Chuẩn":0,"Cảnh Báo":0,"Nghiêm trọng":0}
    for t in tickets:
        report = classify_sla(t)
        stats[report] += 1
    for k,v in stats.items():
        print(f"{k}: {v} ticket")
def evaluate_ticket(tickets):
    print("--- Phân loại SLA tự động ---")
    for t in tickets:
        report = classify_sla(t)
        print(f"{t['id']} | {t['document']} | SLA: {report}")
def main():
    while True:
        print("""
=== HỆ THỐNG QUẢN LÝ TICKET ===
1. Hiển thị danh sách ticket
2. Tiếp Nhận ticket mới
3. Cập nhật tiến độ xử lý
4. Xóa ticket khỏi hệ thống
5. Tìm kiếm yêu cầu hỗ trợ
6. Thống kê chất lượng dịch vụ
7. Phân loại trạng thái SLA tự động
8. Thoát chương trình
""")
        try:
            choice = int(input("Nhập Lựa chọn 1 --> 8 : "))
        except ValueError:
            print("Lỗi định dạng")
            continue
        match choice:
            case 1: list_ticket(ticket)
            case 2: add_list(ticket)
            case 3: update_ticket(ticket)
            case 4: delete_ticket(ticket)
            case 5: search_ticket(ticket)
            case 6: statistical_ticket(ticket)
            case 7: evaluate_ticket(ticket)
            case 8:
                print("Thoát chương trình!")
                break
            case _: print("Lỗi : chọn lại 1 - 8 ....")

main()
