# Cấu hình danh sách lựa chọn cho kiểu đặt tên ở trang Excel mới
naming_options_excel = [
    ("ten_tb", "Tên thiết bị _ Model"),
    ("ma_ql", "Mã quản lý")
    
]

smart_split_excel_layout = """
# 📊 PHÂN HỆ TÁCH FILE ĐỐI CHIẾU FILE EXCEL (TRANG MỚI ĐỘC LẬP)

***

<|layout|columns=1 1|
<|
### 📄 TÀI LIỆU PDF GỐC
**Chọn file PDF tổng cần xử lý:**
<|{split_file}|file_selector|label=Thả file PDF vào đây hoặc bấm chọn...|extensions=.pdf|width=100%|>

**Từ khóa nhận diện trang bắt đầu:**
<|{keyword}|input|label=Nhập từ khóa cắt file...|width=100%|>
|>

<|
### 🟢 DỮ LIỆU EXCEL ĐỐI CHIẾU
**Chọn file Excel danh sách (Cột F: Tên, G: Model, Z: Số GCN, AB: Mã QL):**
<|{excel_file}|file_selector|label=Thả file Excel danh sách (.xlsx, .xls) vào đây...|extensions=.xlsx,.xls|width=100%|>

**Định dạng tên file xuất ra:**
<|{selected_naming}|selector|lov={naming_options_excel}|dropdown=True|width=100%|>
|>
|>\n\n***

<|⚡ Tiến hành Tách & Khớp Excel|button|on_action=on_smart_split_excel_click|active={split_file != "" and excel_file != ""}|>

***

<|{split_status_excel}|>

<|part|render={show_download_zip_excel and split_zip_path_excel != ''}|
🎉 **Xử lý thành công!**
<|{split_zip_path_excel}|file_download|label=Tải xuống File ZIP kết quả (Khớp Excel)|>
|>
"""