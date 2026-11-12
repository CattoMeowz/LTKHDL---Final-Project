# LLM Usage Log (Nhật Ký Sử Dụng AI)

Mỗi thành viên có trách nhiệm ghi nhận các lần tham khảo công cụ LLM (ChatGPT, Claude, Gemini, Copilot...) phục vụ mục đích giải thích khái niệm, gỡ lỗi cú pháp hoặc tìm hiểu hàm thư viện.

| Ngày | Thành viên | Công cụ | Câu hỏi / Yêu cầu tra cứu | Cách áp dụng và kiểm chứng kết quả |
|---|---|---|---|---|
| 2026-11-10 | Nguyễn Lê Anh Tuấn | Antigravity | Hướng dẫn cấu trúc thư mục và khởi tạo repo | Sử dụng script Python để tạo khung chuẩn theo rubric đồ án |
| 2026-11-11 | Võ Hoàng Phúc | Antigravity | Giải thích điều khoản giấy phép ODC-By và các dạng thiên lệch (bias) thường gặp khi thu thập dữ liệu tuyển dụng bằng scraping/NER | Tổng hợp vào mục 3.1 (bản quyền và giới hạn dữ liệu) và đối chiếu trực tiếp với phân bố `search_country`, `first_seen` trong bộ dữ liệu |
| 2026-11-12 | Nguyễn Đức Duy Tân | Antigravity | Hỏi cách kiểm tra trùng lặp ngữ nghĩa (cross-posting) và phát hiện khuyết ẩn trong chuỗi văn bản bằng pandas | Áp dụng `duplicated(subset=...)` cho `(job_title, company, job_location)` và kiểm tra regex xóa `"Show more/Show less"`, tự đối chiếu kết quả trên 12.217 dòng |
| 2026-11-12 | Nguyễn Đức Duy Tân | Antigravity | Giải thích tiêu chí phân biệt ngoại lai thật vs lỗi dữ liệu bằng IQR/Z-score và lý do dùng tương quan Spearman cho phân phối lệch phải | Tự tính bảng thống kê `skew`, `Outliers (IQR)`, `Outliers (|Z|>3)` và kiểm chứng trực quan qua histogram của `skill_count`, `word_count`, `ttr` |
| 2026-11-12 | Nguyễn Lê Anh Tuấn | Antigravity | Tra cứu mẹo thiết kế bố cục `subplots` Matplotlib/Seaborn và cách kiểm toán sai lệch chuẩn hóa vai trò giữa `search_position` và `job_title` | Tự chạy `pd.crosstab` giữa `role_from_search` và `role_from_title`, phát hiện nhiễu từ `Agricultural-Research Engineer` và cập nhật vào kế hoạch tiền xử lý chung |
