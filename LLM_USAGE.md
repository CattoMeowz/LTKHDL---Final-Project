# LLM Usage Log (Nhật Ký Sử Dụng AI)

Nhật ký ghi các lần sử dụng LLM đáng kể, gồm công cụ, nội dung yêu cầu và cách áp dụng hoặc kiểm chứng.

## Phạm vi hỗ trợ và đối chiếu với đề

- Các lượt Antigravity trong bảng ghi nhận việc hỏi về thư viện, phương pháp và khung dự án theo nội dung đã lưu trong nhật ký.
- Các lượt ChatGPT ngày 27 và 29/11 có phần công cụ trực tiếp viết hoặc sửa mã phân tích, biểu đồ, phương pháp, diễn giải và tài liệu. Các kết quả đã được chạy và đối chiếu với CSV như mô tả ở từng dòng.
- Mục 6 của đề giới hạn LLM ở vai trò gia sư và yêu cầu thành viên tự viết phân tích, câu trả lời và phản ánh. Những phần công cụ đã trực tiếp soạn cần được người phụ trách đối chiếu với yêu cầu này trước khi nộp.

Việc tự thực hiện lại của từng thành viên sẽ được ghi sau khi có xác nhận cụ thể. Các lượt chạy do công cụ thực hiện được ghi đúng là kiểm chứng của công cụ.

## Các lần sử dụng

| Ngày | Thành viên | Công cụ | Câu hỏi / Yêu cầu tra cứu | Cách áp dụng và kiểm chứng kết quả |
|---|---|---|---|---|
| 2026-11-27 | Võ Hoàng Phúc | Codex | Đưa làm sạch kỹ năng Q2 vào scikit-learn Pipeline | Bổ sung normalize_skill_documents trong src/text_processing.py, FunctionTransformer trước TF-IDF cho cả baseline và hai mô hình. X_train/X_test dùng job_skills gốc. Chạy toàn bộ notebook, kiểm tra dự đoán chuỗi gốc, rỗng, thiếu và đối chiếu kết quả làm sạch với khóa kiểm toán mẫu. |
| 2026-11-26 | Võ Hoàng Phúc | Codex | Đề xuất mô hình ML cho Q2 | Bổ sung nhãn yếu từ tiêu đề sau khi kiểm tra search_position, Pipeline TF-IDF, baseline, Logistic Regression, Linear SVM, CV theo công ty, phân tích lỗi và hệ số. Sinh viên cần rà lại cách gán nhãn và diễn giải trước khi nộp. |
| 2026-11-25 | Võ Hoàng Phúc | Codex | Rà soát bootstrap theo công ty và xử lý kịch bản khử trùng | Codex bổ sung cell,  sửa module thống kê. Kiểm tra tự động với dữ liệu nhỏ có công ty thiếu và vai trò vắng mặt. Đã chạy toàn bộ Q1 qua Jupyter trên CSV thực tế và lưu output. Sinh viên cần tự rà từng lệnh, viết nhận xét từ output và bổ sung cách đã kiểm chứng khi sử dụng trong bài nộp. |
| 2026-11-10 và 2026-11-12 | Nguyễn Lê Anh Tuấn | Antigravity | Tạo khung repo, hỏi Spearman/Bootstrap CI và Heaps/TTR, bố cục biểu đồ và kiểm toán nhãn vai trò | Dùng script tạo khung repo, viết regex và đối chiếu Mann–Whitney U với kiểm tra độ ổn định, dùng bảng chéo để phát hiện truy vấn `Agricultural-Research Engineer` gây nhiễu. |
| 2026-11-12 | Nguyễn Đức Duy Tân | Antigravity | Cách tính kích thước hiệu ứng Cohen's d cho hai nhóm có cỡ mẫu chênh lệch lớn và triển khai Bootstrap 95% CI | Tự viết hàm tính pooled standard deviation theo công thức chuẩn của Cohen, áp dụng tái lấy mẫu 1.000 lần và đối chiếu với kiểm định phi tham số Mann-Whitney U |
| 2026-11-13 | Nguyễn Đức Duy Tân | Antigravity | Công thức tính tỷ số ưu thế (Odds Ratio) kèm khoảng tin cậy 95% (Woolf method) và kiểm định Chi-square độc lập cho bảng chéo | Xây dựng hàm tính OR kèm sai số chuẩn log-odds, kiểm tra điều kiện kỳ vọng với scipy.stats.chi2_contingency và đối chiếu khi thay đổi ngưỡng phân loại quy mô công ty |
| 2026-11-20 | Nguyễn Lê Anh Tuấn | Antigravity | Thiết kế Pipeline, tách nhóm công ty, tương thích ma trận dense với HistGradientBoosting và diễn giải tầm quan trọng | Thử đóng gói TF-IDF và one-hot trong ColumnTransformer, chọn tham số trên train, giữ test riêng và dùng hệ số để đọc tín hiệu kỹ năng. |
| 2026-11-27 | Nguyễn Lê Anh Tuấn | ChatGPT | Rà soát Q5 theo đề và hỗ trợ hoàn thiện Q5–Q6 | Kiểm tra ghép `job_link`, số dòng, nhãn hình và bootstrap. Công cụ trực tiếp viết hoặc sửa mã phân tích, biểu đồ, diễn giải và kết luận. Đã thử khóa trùng, thiếu, rỗng, chạy trên ba CSV từ kernel sạch và cập nhật số liệu README. |
| 2026-11-11 | Võ Hoàng Phúc | Antigravity | Giải thích điều khoản giấy phép ODC-By và các dạng thiên lệch (bias) thường gặp khi thu thập dữ liệu tuyển dụng bằng scraping/NER | Tổng hợp vào mục 3.1 (bản quyền và giới hạn dữ liệu) và đối chiếu trực tiếp với phân bố `search_country`, `first_seen` trong bộ dữ liệu |
| 2026-11-12 | Nguyễn Đức Duy Tân | Antigravity | Hỏi cách kiểm tra trùng lặp ngữ nghĩa (cross-posting) và phát hiện khuyết ẩn trong chuỗi văn bản bằng pandas | Áp dụng `duplicated(subset=...)` cho `(job_title, company, job_location)` và kiểm tra regex xóa `"Show more/Show less"`, tự đối chiếu kết quả trên 12.217 dòng |
| 2026-11-12 | Nguyễn Đức Duy Tân | Antigravity | Giải thích tiêu chí phân biệt ngoại lai thật vs lỗi dữ liệu bằng IQR/Z-score và lý do dùng tương quan Spearman cho phân phối lệch phải | Tự tính bảng thống kê `skew`, `Outliers (IQR)`, `Outliers (|Z|>3)` và kiểm chứng trực quan qua histogram của `skill_count`, `word_count`, `ttr` |
| 2026-11-29 | Nguyễn Lê Anh Tuấn (yêu cầu rà soát cả nhóm) | ChatGPT | Rà soát thu thập, khám phá, Q1–Q6 và tổng kết §3.5 | Công cụ trực tiếp sửa mã, phương pháp, hình, diễn giải và README, rồi đối chiếu kết quả chạy trên ba CSV gốc. Công cụ cũng hỗ trợ khung phản ánh để từng thành viên tự viết. |
| 2026-11-29 | Nhóm | ChatGPT | Kiểm tra và hiệu đính thông tin nguồn, giấy phép và phạm vi thu thập ở mục 3.1 | Công cụ đối chiếu metadata Kaggle, văn bản ODC-By và ba CSV gốc, rồi cập nhật thông tin nguồn trong notebook và README. |
| 2026-11-29 | Nhóm | ChatGPT | Rà soát và cải thiện mục 3.2 theo các tiêu chí trong đề | Công cụ trực tiếp bổ sung kiểm tra cấu trúc, khóa, ngoại lai và dữ liệu khuyết, chỉnh mã khám phá và hiệu đính nhận xét theo đầu ra. Notebook được chạy lại trên ba CSV gốc. |
| 2026-11-29 | Nhóm | ChatGPT | Rà soát và hiệu chỉnh câu hỏi nghiên cứu, động lực và Pipeline theo mục 3.3 | Công cụ trực tiếp hiệu chỉnh cách diễn đạt Q1, Q3, Q4 và Q5, đồng bộ bảng câu hỏi, đưa bước suy vai trò và xử lý quốc gia khuyết vào Pipeline Q6 và kiểm tra đầu vào thô. |
| 2026-11-29 | Nhóm | ChatGPT | Đối chiếu phần phân tích từng câu với mục 3.4 | Công cụ trực tiếp sửa đơn vị và mô tả hình ở Q1, bổ sung nhật ký số tin và hiệu đính diễn giải ở Q3, làm rõ mẫu phân tầng Q4. Đã chạy lại Q1, Q3 và Q4 trên CSV gốc và đối chiếu kết quả với bản trước. |
| 2026-11-29 | Nhóm | ChatGPT | Tập hợp §3.5 vào notebook và rà văn phong các notebook | Công cụ chuyển nội dung tổng kết có sẵn trong README sang notebook, đối chiếu với kết quả lưu, kiểm tra liên kết và báo các đoạn diễn đạt cần nhóm rà lại. |
| 2026-11-29 | Nhóm | ChatGPT | Hoàn thiện thông tin bàn giao, phạm vi LLM và khả năng tái lập | Công cụ ghi xác nhận dataset đã được duyệt theo thông tin nhóm cung cấp, hiệu đính mô tả phương pháp, thêm notebook tổng kết vào thứ tự đọc và cố định phiên bản dữ liệu cùng các thư viện trực tiếp theo môi trường đã kiểm chứng. |
| 2026-11-29 | Nhóm | ChatGPT | Soạn dự thảo phản ánh theo kết quả đã có | Theo yêu cầu của nhóm, công cụ đề xuất các khó khăn, cách xử lý và bài học dựa trên notebook và nhật ký. Các đoạn được đánh dấu dự thảo chờ từng thành viên xác nhận, chưa xác nhận đó là trải nghiệm trực tiếp của cá nhân. |
