import fitz  # PyMuPDF
import os

# ==============================================================================
# 🎯 CẤU HÌNH ĐƯỜNG DẪN FILE CỦA BẠN TẠI ĐÂY
# ==============================================================================
INPUT_PDF = r"D:\Giai nen rar\Cert-GST_VN2026050306HF_2237.pdf"  # Thay bằng đường dẫn file PDF thật của bạn
OUTPUT_PDF = r"D:\Smart_PDF_Tool\file_ket_qua_truc_quan.pdf"  # File kết quả đầu ra

def draw_debug_boxes(pdf_path, output_path):
    if not os.path.exists(pdf_path):
        print(f"❌ Không tìm thấy file gốc tại: {pdf_path}")
        print("Vui lòng sửa lại đường dẫn ở biến INPUT_PDF ở đầu file code nhé bạn!")
        return

    doc = fitz.open(pdf_path)
    page = doc[0] # Kiểm tra trang đầu tiên
    
    print("--- 🔍 BẮT ĐẦU QUÉT TỌA ĐỘ TRỰC QUAN ---")
    
    # Danh sách các từ khóa cần vẽ để kiểm tra
    keywords = ["Mã số GCN", "Mã quản lý", "Thiết bị", "Kiểu máy", "Model"]
    
    for kw in keywords:
        # Tìm kiếm không phân biệt hoa thường (flags=1)
        rects = page.search_for(kw, flags=1)
        
        if rects:
            for idx, rect in enumerate(rects):
                print(f"📌 Tìm thấy từ khóa '{kw}': Tọa độ góc [x0:{int(rect.x0)}, y0:{int(rect.y0)} -> x1:{int(rect.x1)}, y1:{int(rect.y1)}]")
                
                # 🟩 1. Vẽ khung màu XANH LÁ bao quanh chính xác từ khóa gốc
                page.add_rect_annot(rect).set_colors(stroke=(0, 1, 0), fill=None)
                
                # 🟥 2. Giả lập một chiếc hộp dịch PHẢI 500px (Chiều cao giữ nguyên)
                box_right = fitz.Rect(rect.x1, rect.y0 - 2, rect.x1 + 500, rect.y1 + 2)
                page.add_rect_annot(box_right).set_colors(stroke=(1, 0, 0), fill=None)
                txt_right = page.get_text("text", clip=box_right).strip().replace('\n', ' ')
                print(f"   -> Chữ nhặt được bên PHẢI: '{txt_right}'")
                
                # 🟦 3. Giả lập một chiếc hộp dịch XUỐNG DƯỚI 40px (Vì text dòng thô xếp dọc)
                box_down = fitz.Rect(rect.x0, rect.y1, rect.x1 + 300, rect.y1 + 40)
                page.add_rect_annot(box_down).set_colors(stroke=(0, 0, 1), fill=None)
                txt_down = page.get_text("text", clip=box_down).strip().replace('\n', ' ')
                print(f"   -> Chữ nhặt được bên DƯỚI:  '{txt_down}'")
        else:
            print(f"❌ Không tìm thấy từ khóa '{kw}' nào trên trang.")

    # Lưu file ra một bản copy mới
    doc.save(output_path)
    doc.close()
    print(f"\n🎉 THÀNH CÔNG! Đã xuất file trực quan tại: {output_path}")
    print("Bạn hãy mở file này lên để xem các ô khoanh vùng màu XANH / ĐỎ / XANH DƯƠNG nhé!")

if __name__ == "__main__":
    draw_debug_boxes(INPUT_PDF, OUTPUT_PDF)