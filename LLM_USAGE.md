# LLM Usage Log (Nhật Ký Sử Dụng AI)

Mỗi thành viên có trách nhiệm ghi nhận các lần tham khảo công cụ LLM (ChatGPT, Claude, Gemini, Copilot...) phục vụ mục đích giải thích khái niệm, gỡ lỗi cú pháp hoặc tìm hiểu hàm thư viện.

| Ngày | Thành viên | Công cụ | Câu hỏi / Yêu cầu tra cứu | Cách áp dụng và kiểm chứng kết quả |
|---|---|---|---|---|
| 2026-11-10 | Nguyễn Lê Anh Tuấn | Antigravity | Hướng dẫn cấu trúc thư mục và khởi tạo repo | Sử dụng script Python để tạo khung chuẩn theo rubric đồ án |
| 2026-11-12 | Nguyễn Lê Anh Tuấn | Antigravity | Tham khảo phương pháp Bootstrap CI cho hệ số tương quan Spearman và ý nghĩa định luật Heaps với chỉ số TTR | Tự viết hàm trích xuất regex, kiểm định Mann-Whitney U và đối chiếu kết quả với kiểm tra độ ổn định |
| 2026-11-12 | Nguyễn Đức Duy Tân | Antigravity | Cách tính kích thước hiệu ứng Cohen's d cho hai nhóm có cỡ mẫu chênh lệch lớn và triển khai Bootstrap 95% CI | Tự viết hàm tính pooled standard deviation theo công thức chuẩn của Cohen, áp dụng tái lấy mẫu 1.000 lần và đối chiếu với kiểm định phi tham số Mann-Whitney U |
| 2026-11-13 | Nguyễn Đức Duy Tân | Antigravity | Công thức tính tỷ số ưu thế (Odds Ratio) kèm khoảng tin cậy 95% (Woolf method) và kiểm định Chi-square độc lập cho bảng chéo | Xây dựng hàm tính OR kèm sai số chuẩn log-odds, kiểm tra điều kiện kỳ vọng với scipy.stats.chi2_contingency và đối chiếu khi thay đổi ngưỡng phân loại quy mô công ty |
| 2026-11-20 | Nguyễn Lê Anh Tuấn | Antigravity | Thiết kế Pipeline scikit-learn chống rò rỉ thực thể (Entity Leakage) với GroupShuffleSplit và StratifiedGroupKFold, giải quyết tương thích Dense Array cho HistGradientBoosting và xử lý Permutation Importance đa chiều | Đóng gói toàn bộ tiền xử lý TF-IDF và One-Hot vào ColumnTransformer với sparse_threshold=0, tinh chỉnh siêu tham số chỉ trên tập huấn luyện, đánh giá tập kiểm tra một lần duy nhất và kết hợp hệ số hồi quy để phân định ranh giới kỹ năng |

