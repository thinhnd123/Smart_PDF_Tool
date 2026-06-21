# Cấu hình danh sách lựa chọn đặt tên để người dùng click chọn
naming_options = [
    ("ma_ql", "🗂️ Đặt tên theo Mã Quản Lý"),
    ("so_gcn", "📜 Đặt tên theo Số Giấy Chứng Nhận"),
    ("ten_tb", "⚖️ Đặt tên theo Tên Thiết Bị + Model")
]

smart_split_layout = """
# 🧠 TÁCH PDF NÂNG CAO & ĐẶT TÊN TỰ ĐỘNG BẰNG REGEX
---
Chọn file PDF tổng cần xử lý:
<|{split_file}|file_selector|label=Chọn file PDF gốc...|extensions=.pdf|>

<|layout|columns=1 1|gap=2rem|
<|part|
Từ khóa để nhận diện điểm cắt (Khớp chuẩn 100%):
<|{keyword}|input|label=Ví dụ: Giấy chứng nhận|>
|>

<|part|
Chọn phương thức đặt tên file tự động sau khi tách:
<|{selected_naming}|selector|lov={naming_options}|dropdown=True|>
|>
|>\n

<|BẮT ĐẦU PHÂN TÍCH & TÁCH FILE|button|on_action=on_smart_split_click|style=margin-top:20px; margin-bottom:20px; background-color:#17a2b8; color:white;|>\n

### 📊 Trạng thái xử lý:
**<|{split_status}|>**

<|{split_zip_path}|file_download|label=📥 Tải file ZIP chứa các file đã đổi tên|render={show_download_zip}|>
"""