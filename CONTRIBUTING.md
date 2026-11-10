# Quy Chuẩn Làm Việc Nhóm (Team Workflow & Git Rules)

1. **Nhánh chính (`main`):**
   - Luôn luôn ở trạng thái chạy được (runnable) từ đầu đến cuối không lỗi.
   - Tuyệt đối không push code trực tiếp lên `main`.
2. **Quy tắc đặt tên nhánh (Branch Naming):**
   - Cú pháp: `feat/<tên-thành-viên>-<chủ-đề>`
   - Ví dụ:
     * `feat/phuc-q1-q2`
     * `feat/tan-q3-q4`
     * `feat/tuan-q5-q6-ml`
3. **Quy trình Pull Request (PR):**
   - Khi hoàn thành tính năng, tạo PR vào `main`.
   - Cần ít nhất 1 thành viên review và approve trước khi merge.
4. **Quy tắc Code & Notebook:**
   - Markdown giải thích rõ trước mỗi ô code.
   - Báo cáo số dòng (`row count`) sau mỗi bước lọc/ghép dữ liệu.
   - Đồ thị phải có đầy đủ title, nhãn trục kèm đơn vị, legend.
   - Hàm dùng chung viết trong `src/`, không copy-paste giữa các notebook.
   - Tuyệt đối không commit tệp dữ liệu lớn (`data/raw/`, `data/processed/`) hoặc file `kaggle.json`.
