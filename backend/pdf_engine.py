import os
import shutil
import openpyxl
import xlwings as xw
from pypdf import PdfMerger, PdfReader, PdfWriter

# --- CÁC HÀM CŨ (GỘP/TÁCH THỦ CÔNG) ---
def engine_merge_pdfs(file_paths, output_dir="./temp_uploads"):
    if not file_paths: return None, "⚠️ Vui lòng chọn ít nhất một file PDF!"
    try:
        merger = PdfMerger()
        for path in file_paths: merger.append(path)
        output_path = os.path.join(output_dir, "ket_qua_gop.pdf")
        merger.write(output_path)
        merger.close()
        return output_path, "✅ Gộp file thành công!"
    except Exception as e: return None, f"❌ Lỗi gộp file: {str(e)}"

def engine_split_pdf(file_path, page_range, output_dir="./temp_uploads"):
    if not file_path: return None, "⚠️ Vui lòng chọn file PDF cần tách!"
    try:
        reader = PdfReader(file_path)
        writer = PdfWriter()
        total_pages = len(reader.pages)
        if "-" in page_range: start, end = map(int, page_range.split("-"))
        else: start = end = int(page_range)
        start_idx = max(0, start - 1)
        end_idx = min(total_pages, end)
        for page_num in range(start_idx, end_idx): writer.add_page(reader.pages[page_num])
        output_path = os.path.join(output_dir, f"ket_qua_tach_{page_range}.pdf")
        with open(output_path, "wb") as f: writer.write(f)
        return output_path, f"✅ Tách thành công! (Tổng số trang gốc: {total_pages})"
    except Exception as e: return None, f"❌ Lỗi: {str(e)}"


# --- HÀM MỚI TÍCH HỢP: TỰ ĐỘNG HÓA THEO THƯ MỤC CẤU HÌNH ---
def engine_auto_process_folder(folder_a, excel_template, file_chuan, output_excel, final_pdf):
    """Bộ não xử lý luồng tự động hóa chạy hàng loạt từ thư mục"""
    # Kiểm tra các đường dẫn nhập vào từ giao diện
    if not (os.path.exists(folder_a) and os.path.exists(excel_template) and os.path.exists(file_chuan)):
        return "❌ Thất bại: Vui lòng kiểm tra lại chính xác các đường dẫn thư mục/file mẫu!"
    
    # Tạo thư mục đầu ra nếu chưa có
    for d in [output_excel, final_pdf]:
        if not os.path.exists(d): os.makedirs(d)

    try:
        # Nạp danh sách chuẩn
        data_dict = {}
        wb_chuan = openpyxl.load_workbook(file_chuan, data_only=True)
        sheet_chuan = wb_chuan.active
        for row in sheet_chuan.iter_rows(min_row=2, max_col=3, values_only=True):
            ma_ql = str(row[0]).strip() if row[0] else None
            if ma_ql: data_dict[ma_ql] = {"tt1": row[1] if row[1] else "", "tt2": row[2] if row[2] else ""}
        wb_chuan.close()

        pdf_files = [f for f in os.listdir(folder_a) if f.lower().endswith('.pdf')]
        if not pdf_files: return "⚠️ Không tìm thấy file PDF nào trong thư mục A."

        # Chạy Excel ngầm
        app = xw.App(visible=False)
        
        for pdf_file in pdf_files:
            ma_quan_ly = os.path.splitext(pdf_file)[0]
            pdf_goc_path = os.path.join(folder_a, pdf_file)
            new_excel_path = os.path.join(output_excel, f"{ma_quan_ly}.xlsx")
            pdf_temp = os.path.join(output_excel, f"{ma_quan_ly}_temp.pdf")
            pdf_ket_qua = os.path.join(final_pdf, f"{ma_quan_ly}.pdf")

            # 1. Tạo & Điền Excel
            shutil.copy(excel_template, new_excel_path)
            wb = openpyxl.load_workbook(new_excel_path)
            sheet = wb.active
            sheet["B2"] = ma_quan_ly
            if ma_quan_ly in data_dict:
                sheet["B3"] = data_dict[ma_quan_ly]["tt1"]
                sheet["B4"] = data_dict[ma_quan_ly]["tt2"]
            wb.save(new_excel_path)
            wb.close()

            # 2. Xuất PDF tạm từ Excel
            wb_xw = app.books.open(new_excel_path)
            wb_xw.active.to_pdf(path=pdf_temp)
            wb_xw.close()

            # 3. Gộp PDF
            merger = PdfMerger()
            merger.append(pdf_goc_path)
            merger.append(pdf_temp)
            merger.write(pdf_ket_qua)
            merger.close()

            if os.path.exists(pdf_temp): os.remove(pdf_temp)

        app.quit()
        return f"🎉 Đã xử lý tự động thành công {len(pdf_files)} hồ sơ thiết bị!"
    except Exception as e:
        return f"❌ Lỗi trong quá trình chạy ngầm: {str(e)}"