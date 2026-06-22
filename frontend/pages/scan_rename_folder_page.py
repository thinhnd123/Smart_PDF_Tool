naming_options_folder = [
    ("ma_ql", "Mã quản lý thiết bị"),
    ("so_gcn", "Mã số Giấy chứng nhận"),
    ("ten_tb", "Tên thiết bị + Kiểu máy"),
    ("ten_khong_model", "Tên thiết bị"),
    ("model_khong_ten", "Kiểu máy"),
    ("ma_xuat_xuong", "Mã xuất xưởng"),
    ("ten_ma_xuat_xuong", "Tên + Mã xuất xưởng"),
    ("ten_dac_trung", "Tên + Đặc trưng kỹ thuật"),
    ("ten_model_nsx", "Tên + Model + Nhà sản xuất"),
    ("ten_model_dac_trung", "Tên + Model + Đặc trưng")
]

scan_rename_folder_layout = """
# 📁 ĐỔI TÊN PDF SCAN THEO EXCEL (FOLDER)

***

### 📂 Thư mục PDF đã tách sẵn

<|{scan_folder}|input|label=Nhập đường dẫn thư mục PDF|width=100%|>

### 📊 File Excel đối chiếu

<|{excel_file}|file_selector|extensions=.xlsx,.xls|width=100%|>

### 📝 Kiểu đặt tên

<|{selected_naming}|selector|lov={naming_options_folder}|dropdown=True|width=100%|>

***

<|🚀 Bắt đầu đổi tên|button|on_action=on_scan_rename_folder_click|>

***

<|{scan_folder_status}|>

<|{scan_folder_output}|>
"""