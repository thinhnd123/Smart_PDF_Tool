from backend.pdf_engine import engine_merge_pdfs, engine_split_pdf

# Tự quản lý các biến của riêng trang này
merge_files = []
merge_status = ""
merged_file_path = None
show_download_merge = False

split_file = ""
page_range = "1-3"
split_status = ""
split_file_path = None
show_download_split = False

tools_layout = """
# 🛠️ CÔNG CỤ XỬ LÝ PDF NHANH
---
<|layout|columns=1|gap=2rem|
<|part|
### 📑 1. Gộp nhiều file PDF thủ công
<|{merge_files}|file_selector|label=Chọn các file PDF...|multiple=True|extensions=.pdf|>
<|GỘP FILE|button|on_action=on_merge_click|active={len(merge_files)>0}|style=margin-top:10px;|>\n
**<|{merge_status}|>**
<|{merged_file_path}|file_download|label=📥 Tải file gộp về máy|render={show_download_merge}|>
|>\n
***
<|part|
### ✂️ 2. Tách file PDF theo khoảng trang
<|{split_file}|file_selector|label=Chọn file PDF gốc cần tách...|extensions=.pdf|>
Khoảng trang cần lấy:
<|{page_range}|input|label=Ví dụ: 1-5 hoặc 3|>
<|TÁCH FILE|button|on_action=on_split_click|active={bool(split_file)}|style=margin-top:10px;|>\n
**<|{split_status}|>**
<|{split_file_path}|file_download|label=📥 Tải file tách về máy|render={show_download_split}|>
|>
|>\n
"""

def on_merge_click(state): 
    state.merge_status = "⚡ Đang xử lý gộp file..."
    result_path, message = engine_merge_pdfs(state.merge_files)
    state.merge_status = message
    if result_path:
        state.merged_file_path = result_path
        state.show_download_merge = True

def on_split_click(state): 
    state.split_status = "⚡ Đang xử lý tách file..."
    result_path, message = engine_split_pdf(state.split_file, state.page_range)
    state.split_status = message
    if result_path:
        state.split_file_path = result_path
        state.show_download_split = True