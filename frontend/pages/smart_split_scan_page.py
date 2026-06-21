# Danh sách tùy chọn đặt tên cho phân hệ Scan
naming_options_scan = [
    ("ma_ql", "Mã quản lý thiết bị"),
    ("so_gcn", "Mã số Giấy chứng nhận"),
    ("ten_tb", "Tên thiết bị + Kiểu máy"),
    # Các option mới
    ("ten_khong_model", "Tên thiết bị (không model)"),
    ("model_khong_ten", "Kiểu máy (không tên)"),
    ("ma_xuat_xuong", "Mã xuất xưởng / Seri"),
    ("ten_ma_xuat_xuong", "Tên + Mã xuất xưởng"),
    ("ten_dac_trung", "Tên + Đặc trưng kỹ thuật"),
    ("ten_model_nsx", "Tên + Model + Nhà sản xuất"),
    ("ten_model_dac_trung", "Tên + Model + Đặc trưng kỹ thuật"),
]

smart_split_scan_layout = """
<|part|class_name=card-panel|
# 👁️ TÁCH PDF THÔNG MINH CHO FILE SCAN (CÔNG NGHỆ OCR)
---
✅ **Hỗ trợ nhiều kiểu đặt tên**: Mã GCN, Mã quản lý, Tên+Model, Seri, Đặc trưng kỹ thuật, v.v.
|>

<br/>

<|layout|columns=1 1|gap=1.5rem|
<|part|class_name=card-panel|
### 📝 1. Tiêu chí đặt tên file
Chọn thông tin muốn đặt tên sau khi đối chiếu Excel:
<|{selected_naming}|selector|lov={naming_options_scan}|dropdown=True|class_name=taipy-input|>\n
*(Hệ thống sẽ tự động lấy dữ liệu từ các cột tương ứng trong Excel)*
|>

<|part|class_name=card-panel|
### 📁 2. Tải lên tệp tin Scan & Excel
Chọn tệp PDF dạng ảnh quét (Scan):
<|{split_file}|file_selector|label=Kéo thả tệp PDF Scan vào đây|extensions=.pdf|>

Chọn tệp dữ liệu Excel để đối chiếu:
<|{excel_file}|file_selector|label=Kéo thả tệp Excel vào đây|extensions=.xlsx,.xls|>
|>
|>

<br/>

<|part|class_name=btn-action|
<|🚀 KÍCH HOẠT QUÉT OCR & TÁCH FILE|button|on_action=on_smart_split_scan_click|>
|>

<br/>

### 📊 Trạng thái xử lý:
<|part|class_name=status-box|
<|{split_status_scan}|>
|>

<|{split_zip_path_scan}|file_download|active={show_download_zip_scan}|label=📥 Tải bộ file đã tách và đổi tên|>
"""