import fitz

pdf_path = r"D:\Giai nen rar\Cert-GST_VN2026050306HF_2237.pdf"  # Đường dẫn file thật
doc = fitz.open(pdf_path)
page = doc[0]

# Thử nghiệm với từ khóa "Mã số GCN"
keyword = "Mã số GCN"
rects = page.search_for(keyword)

if rects:
    rect = rects[0]
    # Vẽ khung XANH LÁ vào từ khóa gốc
    page.add_rect_annot(rect).set_colors(stroke=(0, 1, 0)) 
    
    # Giả lập vùng quét dịch phải 500 pixel
    shift_right = 500 
    search_area = fitz.Rect(rect.x1, rect.y0 - 5, rect.x1 + shift_right, rect.y1 + 5)
    
    # Vẽ khung ĐỎ vào vùng sẽ lấy chữ
    page.add_rect_annot(search_area).set_colors(stroke=(1, 0, 0))
    
    # In ra thử chữ nhặt được
    print("Chữ nhặt được với 500px:", page.get_text("text", clip=search_area).strip())

doc.save(r"D:\ThuMucA\file_kiem_tra_toado.pdf")
doc.close()
print("Đã xuất file kiểm tra. Bạn hãy mở file 'file_kiem_tra_toado.pdf' để xem khung đỏ quét trúng ô chữ chưa nhé!")