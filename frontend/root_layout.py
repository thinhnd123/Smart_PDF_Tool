menu_lov = [
    ("Trang_Chu", "Trang Chủ"),
    ("Tu_Dong_Hoa_Ho_So", "Tự Động Hóa Hồ Sơ"),  # Đã sửa lại đúng tên biến khớp với app.py
    ("Tien_Ich_PDF", "Tiện Ích PDF"),
    ("Smart_Split", "Tách PDF Thông Minh"),
    ("Smart_Split_Excel", "Tách PDF theo Excel"),
    #("Smart_Split_Scan", "Tách PDF Scan (OCR)"),  # <-- Thêm dòng này để menu xuất hiện nút bấm mới
    ("Scan_Rename_Folder", "Đổi tên PDF Scan (Folder)")
]

root_layout = """
<|layout|columns=1 4|gap=2rem|
<|part|class_name=sidebar-panel|
## **PDF SMART**
*Phiên bản nội bộ v1.0*
***
### 📌 MENU CHỨC NĂNG:

<|{menu_lov}|menu|lov={menu_lov}|on_action=on_menu_select|>

***
<|toggle|theme|> Chế độ Sáng/Tối
|>

<|part|style=padding:0.5rem;|
<|content|>
|>
|>
"""