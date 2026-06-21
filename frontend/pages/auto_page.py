auto_layout = """
# ⚡ TIỆN ÍCH TỰ ĐỘNG HÓA HỒ SƠ HÀNG LOẠT
---

<|layout|columns=1 1|gap=1.5rem|
<|part|class_name=card-panel|
### 📂 Đường dẫn đầu vào
Thư mục chứa file PDF gốc (Thư mục A):
<|{folder_a}|input|class_name=taipy-input|label=Ví dụ: D:\\ThuMucA|>

Đường dẫn file Excel biểu mẫu (Template):
<|{excel_template}|input|class_name=taipy-input|label=Ví dụ: D:\\Mau\\form.xlsx|>

Đường dẫn file Excel dữ liệu chuẩn:
<|{file_chuan}|input|class_name=taipy-input|label=Ví dụ: D:\\Mau\\DanhSachChuan.xlsx|>
|>

<|part|class_name=card-panel|
### 💾 Cấu hình đầu ra
Thư mục lưu các file Excel mới được sinh ra:
<|{output_excel}|input|class_name=taipy-input|label=Ví dụ: D:\\ThuMucExcelMoi|>

Thư mục xuất file PDF Kết quả cuối cùng:
<|{final_pdf}|input|class_name=taipy-input|label=Ví dụ: D:\\ThuMucKetQua|>
|>
|>

<br/>
<|part|class_name=btn-action|
<|KÍCH HOẠT TIẾN TRÌNH TỰ ĐỘNG|button|on_action=on_run_auto_click|>
|>

### 📊 Trạng thái hệ thống:
<|part|class_name=status-box|
<|{auto_status}|>
|>
"""