import os
import taipy as tp
from taipy.gui import navigate

# ==============================================================================
# --- IMPORT CÁC GIAO DIỆN (ĐÚNG THEO FILE GỐC CỦA BẠN) ---
# ==============================================================================
from frontend.root_layout import root_layout, menu_lov
from frontend.pages.home_page import home_layout
from frontend.pages.auto_page import auto_layout  
from frontend.pages.tools_page import tools_layout
from frontend.pages.smart_split_page import smart_split_layout, naming_options

# Import thêm trang Excel mới độc lập
from frontend.pages.smart_split_excel_page import smart_split_excel_layout, naming_options_excel

# Tìm nhóm import frontend của bạn và dán thêm dòng này xuống dưới:
from frontend.pages.smart_split_scan_page import smart_split_scan_layout, naming_options_scan

from frontend.pages.scan_rename_folder_page import (
    scan_rename_folder_layout,
    naming_options_folder
)

scan_folder = ""
scan_folder_status = ""
scan_folder_output = ""

# ==============================================================================
# --- KHỞI TẠO TẤT CẢ CÁC BIẾN TRẠNG THÁI (GLOBAL STATE) ---
# ==============================================================================
# Biến của Trang 2 (Tự động hóa)
folder_a = r"D:\ThuMucA"
excel_template = r"D:\Mau\form.xlsx"
file_chuan = r"D:\Mau\DanhSachChuan.xlsx"
output_excel = r"D:\ThuMucExcelMoi"
final_pdf = r"D:\ThuMucKetQua"
auto_status = "Đang chờ cấu hình từ người dùng..."

# Biến của Trang 3 (Tiện ích PDF cũ)
merge_files = []
merge_status = ""
merged_file_path = None
show_download_merge = False

split_file = ""
page_range = "1-3"
split_status = ""
split_file_path = None
show_download_split = False

# Biến bổ sung cho Trang 4 (Tách PDF thông minh nâng cao - GỐC)
keyword = "GIẤY CHỨNG NHẬN HIỆU CHUẨN"
selected_naming = "ma_ql"  
split_zip_path = None
show_download_zip = False

# 🔥 KHAI BÁO BIẾN CHO PHÂN HỆ EXCEL MỚI (BẮT BUỘC Ở ĐÂY ĐỂ ĐÁP ỨNG TAIPY SCOPE)
excel_file = ""           
split_status_excel = ""   
split_zip_path_excel = "" 
show_download_zip_excel = False 

# 🔥 KHAI BÁO BIẾN CHO PHÂN HỆ SCAN OCR MỚI
split_status_scan = "Đang chờ tệp PDF Scan từ người dùng..."
split_zip_path_scan = ""
show_download_zip_scan = False


# ==============================================================================
# --- ĐỊNH NGHĨA CÁC HÀM SỰ KIỆN ---
# ==============================================================================
def on_menu_select(state, action, info):
    """Điều hướng trang khi click Sidebar"""
    page_name = info.get("args")[0]
    navigate(state, to=page_name)


def on_smart_split_click(state):
    """Luồng cũ: Cào chữ từ PDF tự động (Giữ nguyên gốc 100%)"""
    if not state.split_file:
        state.split_status = "⚠️ Vui lòng chọn file PDF cần tách!"
        return
        
    state.split_status = "⏳ Hệ thống đang quét cấu trúc và tiến hành đổi tên hàng loạt..."
    from backend.smart_splitter import smart_split_pdf
    
    actual_naming_type = state.selected_naming
    if isinstance(actual_naming_type, (tuple, list)):
        actual_naming_type = actual_naming_type[0]
        
    path, msg = smart_split_pdf(state.split_file, state.keyword, actual_naming_type)
    
    state.split_status = msg
    if path:
        state.split_zip_path = path
        state.show_download_zip = True


# 🔥 HÀM SỰ KIỆN MỚI: XỬ LÝ TÁCH ĐỐI CHIẾU THEO EXCEL (TRANG MỚI)
def on_smart_split_excel_click(state):
    """Luồng mới: Trích xuất mã GCN rồi tra cứu chéo sang file Excel"""
    if not state.split_file:
        state.split_status_excel = "⚠️ Vui lòng chọn file PDF gốc cần tách!"
        return
    if not state.excel_file:
        state.split_status_excel = "⚠️ Vui lòng tải lên file dữ liệu Excel đối chiếu!"
        return
        
    state.split_status_excel = "⏳ Đang bốc mã GCN từ PDF và tiến hành tra cứu, đối chiếu danh sách Excel..."
    
    from backend.smart_splitter import smart_split_pdf_with_excel
    
    actual_naming_type = state.selected_naming
    if isinstance(actual_naming_type, (tuple, list)):
        actual_naming_type = actual_naming_type[0]
        
    path, msg = smart_split_pdf_with_excel(
        pdf_path=state.split_file, 
        excel_path=state.excel_file, 
        keyword=state.keyword, 
        naming_type=actual_naming_type
    )
    
    state.split_status_excel = msg
    if path:
        state.split_zip_path_excel = path
        state.show_download_zip_excel = True

def on_smart_split_scan_click(state):
    """Luồng xử lý OCR file scan ảnh và tách file phối hợp Excel"""
    if not state.split_file:
        state.split_status_scan = "⚠️ Vui lòng chọn file PDF Scan định dạng ảnh quét!"
        return
    if not state.excel_file:
        state.split_status_scan = "⚠️ Vui lòng tải lên file dữ liệu Excel đối chiếu!"
        return
        
    state.split_status_scan = "⏳ Đang chạy nhận diện chữ OCR (PaddleEngine)... Vui lòng đợi trong giây lát!"
    state.show_download_zip_scan = False # Ẩn nút tải cũ đi để tránh lỗi cache
    
    from backend.scan_splitter import smart_split_scan_pdf_with_excel
    
    actual_naming_type = state.selected_naming
    if isinstance(actual_naming_type, (tuple, list)):
        actual_naming_type = actual_naming_type[0]
        
    path, msg = smart_split_scan_pdf_with_excel(
        pdf_path=state.split_file, 
        excel_path=state.excel_file, 
        naming_type=actual_naming_type
    )
    
    state.split_status_scan = msg
    if path and os.path.exists(path) and os.path.getsize(path) > 0:
        state.split_zip_path_scan = path  # Gán chính xác đường dẫn file vật lý cho Taipy
        state.show_download_zip_scan = True
    else:
        state.split_status_scan = "❌ Lỗi hệ thống: File xuất ra bị rỗng hoặc không thể khởi tạo!"
        
def on_scan_rename_folder_click(state):

    if not state.scan_folder:
        state.scan_folder_status = "⚠️ Chưa nhập thư mục PDF"
        return

    if not state.excel_file:
        state.scan_folder_status = "⚠️ Chưa chọn Excel"
        return

    from backend.scan_rename_folder import rename_scan_folder

    output_path, msg = rename_scan_folder(
        folder_path=state.scan_folder,
        excel_path=state.excel_file,
        naming_type=state.selected_naming
    )

    state.scan_folder_status = msg
    state.scan_folder_output = output_path        

def on_run_auto_click(state):
    state.auto_status = "⏳ Hệ thống đang chạy tự động... Vui lòng đợi!"
    from backend.pdf_engine import engine_auto_process_folder
    message = engine_auto_process_folder(
        state.folder_a, state.excel_template, state.file_chuan, 
        state.output_excel, state.final_pdf
    )
    state.auto_status = message


def on_merge_click(state): 
    state.merge_status = "⚡ Đang xử lý gộp file..."
    from backend.pdf_engine import engine_merge_pdfs
    result_path, message = engine_merge_pdfs(state.merge_files)
    state.merge_status = message
    if result_path:
        state.merged_file_path = result_path
        state.show_download_merge = True


def on_split_click(state): 
    state.split_status = "⚡ Đang xử lý tách file..."
    from backend.pdf_engine import engine_split_pdf
    result_path, message = engine_split_pdf(state.split_file, state.page_range)
    state.split_status = message
    if result_path:
        state.split_file_path = result_path
        state.show_download_split = True


# ==============================================================================
# --- CẤU HÌNH ĐA TRANG ---
# ==============================================================================
pages = {
    "/": root_layout,                      
    "Trang_Chu": home_layout,              
    "Tu_Dong_Hoa_Ho_So": auto_layout,      
    "Tien_Ich_PDF": tools_layout,
    "Smart_Split": smart_split_layout,         # Trang cũ nguyên bản 100%
    "Smart_Split_Excel": smart_split_excel_layout, # 🔥 Đăng ký trang Excel mới độc lập
    "Smart_Split_Scan": smart_split_scan_layout,  # <-- Thêm dòng này vào cuối dict pages
    "Scan_Rename_Folder": scan_rename_folder_layout
}

if __name__ == "__main__":
    if not os.path.exists("./temp_uploads"):
        os.makedirs("./temp_uploads")
        
    gui = tp.Gui(pages=pages)
    
    # 🔥 CHỈ CHỈNH SỬA Ở ĐÂY: Thêm tham số `style_file="style.css"` để nạp giao diện tổng
    gui.run(
        title="Hệ Thống Quản Trị PDF Chuyên Nghiệp", 
        use_reloader=True, 
        port=8050,
        style_file="public/style.css"
    )