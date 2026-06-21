import fitz  # PyMuPDF
import os

# ==============================================================================
# 🎯 CẤU HÌNH ĐƯỜNG DẪN FILE CỦA BẠN TẠI ĐÂY (Vui lòng kiểm tra kỹ đường dẫn)
# ==============================================================================
INPUT_PDF = r"D:\Giai nen rar\CERT_VIETSTAR.pdf"  
OUTPUT_PDF = r"D:\Smart_PDF_Tool\file_ket_qua_truc_quan1.pdf"  

def draw_debug_boxes_trung_anh(pdf_path, output_path):
    if not os.path.exists(pdf_path):
        print(f"❌ Không tìm thấy file gốc tại: {pdf_path}")
        return

    doc = fitz.open(pdf_path)
    page = doc[0]  # Kiểm tra trang đầu tiên chứa thông tin hành chính
    
    print("--- 🔍 BẮT ĐẦU QUÉT TỌA ĐỘ TRỰC QUAN FORM TRUNG - ANH ---")
    
    # 📝 DANH SÁCH TỪ KHÓA TIẾNG ANH ĐÃ ĐƯỢC CẬP NHẬT ĐỂ DÒ CHÍNH XÁC FORM MỚI
    keywords = [
        "Certificate", "Certificate No", "No", 
        "Description", "Equipment", "Sample Name", 
        "Model", "Type", "Specification",
        "Management No", "Device No", "Control No"
    ]
    
    for kw in keywords:
        # Tìm kiếm không phân biệt hoa thường (flags=1)
        rects = page.search_for(kw, flags=1)
        
        if rects:
            for idx, rect in enumerate(rects):
                print(f"📌 [KHỚP] Từ khóa '{kw}': Tọa độ gốc [x0:{int(rect.x0)}, y0:{int(rect.y0)} -> x1:{int(rect.x1)}, y1:{int(rect.y1)}]")
                
                # 🟩 1. Vẽ khung màu XANH LÁ bao quanh chính xác từ khóa gốc
                page.add_rect_annot(rect).set_colors(stroke=(0, 1, 0), fill=None)
                
                # 🟥 2. Giả lập một chiếc hộp dịch PHẢI 500px (Chiều cao giữ nguyên)
                box_right = fitz.Rect(rect.x1, rect.y0 - 2, rect.x1 + 500, rect.y1 + 2)
                page.add_rect_annot(box_right).set_colors(stroke=(1, 0, 0), fill=None)
                txt_right = page.get_text("text", clip=box_right).strip().replace('\n', ' ')
                print(f"   -> Chữ nhặt được bên PHẢI: '{txt_right}'")
                
                # 🟦 3. Giả lập một chiếc hộp dịch XUỐNG DƯỚI 40px
                box_down = fitz.Rect(rect.x0, rect.y1, rect.x1 + 300, rect.y1 + 40)
                page.add_rect_annot(box_down).set_colors(stroke=(0, 0, 1), fill=None)
                txt_down = page.get_text("text", clip=box_down).strip().replace('\n', ' ')
                print(f"   -> Chữ nhặt được bên DƯỚI:  '{txt_down}'")
        else:
            print(f"❌ Không tìm thấy từ khóa '{kw}' nào trên trang.")

    # Xuất toàn bộ text thô kèm tọa độ của từng dòng để chúng ta có thể chọn TỌA ĐỘ CỨNG ngay lập tức
    print("\n--- 📊 DANH SÁCH TEXT THÔ VÀ TỌA ĐỘ TUYỆT ĐỐI CỦA CẢ TRANG TỪ TRÊN XUỐNG DƯỚI ---")
    blocks = page.get_text("blocks")
    for block in blocks:
        # block[0]=x0, block[1]=y0, block[2]=x1, block[3]=y1, block[4]=text
        text_clean = block[4].strip().replace('\n', ' ')
        if text_clean:
            print(f"📍 Tọa độ cứng: [{int(block[0])}, {int(block[1])}, {int(block[3])}] | Text: '{text_clean}'")

    # Lưu file ra một bản copy mới để bạn xem trực quan bằng mắt
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    doc.save(output_path)
    doc.close()
    print(f"\n🎉 THÀNH CÔNG! Đã xuất file trực quan tại: {output_path}")
    print("Bạn hãy mở file PDF kết quả lên xem các ô khoanh vùng, ĐỒNG THỜI COPY TOÀN BỘ KẾT QUẢ IN Ở CỬA SỔ TERMINAL gửi lại đây cho mình nhé!")

if __name__ == "__main__":
    draw_debug_boxes_trung_anh(INPUT_PDF, OUTPUT_PDF)