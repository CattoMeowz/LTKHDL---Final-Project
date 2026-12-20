# Nhật ký sử dụng LLM

Nhật ký ghi lại từng lần nhóm sử dụng đáng kể công cụ LLM (`Antigravity`, `Codex`, `ChatGPT`) theo yêu cầu Mục 6 của đề bài. Mỗi mục gồm bốn thông tin: **ngày**, **công cụ**, **nội dung đã hỏi / yêu cầu**, và **cách sử dụng, chỉnh sửa và kiểm chứng**. Các phần được xếp theo người phụ trách trong [README](README.md#1-thành-viên-nhóm).

## Võ Hoàng Phúc - Thu thập dữ liệu, Q1 và Q2

| Ngày | Công cụ | Nội dung đã hỏi / yêu cầu | Cách sử dụng, chỉnh sửa và kiểm chứng |
|---|---|---|---|
| 2026-11-11 | Antigravity | Giải thích giấy phép ODC-By và thiên lệch khi thu thập tin tuyển dụng bằng scraping, NER. | Tham khảo cho mục 3.1 về giấy phép và giới hạn mẫu. Đối chiếu phạm vi địa lý và thời gian với `search_country`, `first_seen`. |
| 2026-11-25 | Codex | Kiểm tra bootstrap theo công ty của Q1 và các kịch bản khử trùng. | Codex bổ sung ô phân tích và sửa module thống kê. Kiểm tra trên dữ liệu nhỏ có công ty thiếu, vai trò vắng mặt, rồi chạy Q1 trên CSV gốc và lưu kết quả. |
| 2026-11-26 | Codex | Đề xuất mô hình và quy trình dự đoán vai trò cho Q2. | Codex bổ sung nhãn suy từ tiêu đề, Pipeline TF-IDF, baseline, Logistic Regression, Linear SVM, CV theo công ty, phân tích lỗi và hệ số đặc trưng. |
| 2026-11-27 | Codex | Đưa bước làm sạch kỹ năng Q2 vào scikit-learn Pipeline. | Codex bổ sung `normalize_skill_documents` và `FunctionTransformer` trước TF-IDF. Chạy lại notebook, kiểm tra đầu vào gốc, rỗng, thiếu và đối chiếu kết quả làm sạch với khóa nhận diện trùng. |
| 2026-11-29 | ChatGPT | Kiểm tra nguồn, giấy phép, phạm vi thu thập và sửa động lực chọn dữ liệu ở mục 3.1. | Công cụ đối chiếu metadata Kaggle, ODC-By và ba CSV, cập nhật notebook cùng README; viết lại động lực theo hướng tìm hiểu kỹ năng tuyển dụng và lựa chọn hướng học mà nhóm đã thống nhất. |
| 2026-11-29 | ChatGPT | Kiểm tra câu hỏi Q1, đơn vị đo trên biểu đồ và phần diễn giải. | Công cụ chỉnh cách đặt câu hỏi, nhãn đơn vị và diễn giải. Q1 được chạy lại trên CSV gốc và đối chiếu kết quả với bản trước. |

## Nguyễn Đức Duy Tân - Khám phá dữ liệu, Q3 và Q4

| Ngày | Công cụ | Nội dung đã hỏi / yêu cầu | Cách sử dụng, chỉnh sửa và kiểm chứng |
|---|---|---|---|
| 2026-11-12 | Antigravity | Cách tính Cohen's d khi hai nhóm có cỡ mẫu chênh lệch và cách lập bootstrap CI 95%. | Tham khảo công thức độ lệch chuẩn gộp và bootstrap cho Q3. Bản thử dùng 1.000 lượt và đối chiếu Mann-Whitney U. Bản Q3 hiện tại dùng 2.000 lượt bootstrap theo công ty, báo chênh lệch trung bình, Cohen's d và CI. |
| 2026-11-12 | Antigravity | Cách tìm tin nghi đăng lại và giá trị khuyết ẩn trong văn bản bằng pandas. | Áp dụng đối chiếu bộ ba `(job_title, company, job_location)` và kiểm tra dòng giao diện `Show more/Show less` trên 12.217 tin. Bộ ba trùng là dấu hiệu nhận diện tin nghi đăng lại. |
| 2026-11-12 | Antigravity | Cách dùng IQR, z-score để kiểm tra ngoại lai và lý do dùng Spearman cho biến lệch phải. | Tham khảo để lập thống kê độ lệch, số điểm ngoài ngưỡng IQR hoặc z-score và xem biểu đồ phân bố của `skill_count`, `word_count`, `ttr`. |
| 2026-11-13 | Antigravity | Cách tính odds ratio, CI theo Woolf và kiểm định chi-square cho bảng chéo. | Tham khảo ở bản Q4 thử nghiệm. Bản hiện tại báo OR biên dạng ước lượng điểm và dùng bootstrap theo công ty cho CI của chênh lệch Python-R, giữ hai chỉ báo trong cùng một tin. |
| 2026-11-29 | ChatGPT | Kiểm tra cấu trúc, kiểu dữ liệu, khóa nối, ngoại lai, dữ liệu khuyết và quan hệ giữa các cột ở mục 3.2. | Công cụ bổ sung mã kiểm tra, chỉnh phần khám phá và nhận xét theo đầu ra, rồi chạy lại notebook trên ba CSV gốc. |
| 2026-11-29 | ChatGPT | Làm rõ câu hỏi Q3-Q4, kiểm tra số tin sau xử lý và phạm vi các bảng phân tầng. | Công cụ chỉnh câu hỏi, bổ sung báo số tin ở Q3 và diễn giải mẫu vai trò x nhóm đăng tin ở Q4. Chạy lại Q3-Q4, đối chiếu kết quả và sửa mô tả CI trong README cho khớp với chênh lệch Python-R. |

## Nguyễn Lê Anh Tuấn - Q5, Q6 và tổ chức mã dùng chung

| Ngày | Công cụ | Nội dung đã hỏi / yêu cầu | Cách sử dụng, chỉnh sửa và kiểm chứng |
|---|---|---|---|
| 2026-11-10 và 2026-11-12 | Antigravity | Tham khảo cấu trúc repo, Spearman, bootstrap CI, quan hệ độ dài-TTR, bố cục biểu đồ và cách kiểm tra nhãn vai trò. | Tham khảo cho tổ chức mã, trích xuất văn bản và bảng đối chiếu truy vấn-chức danh. Trao đổi ban đầu có Mann-Whitney U và truy vấn `Agricultural-Research Engineer`. Q5 hiện tại dùng tương quan hạng riêng phần theo độ dài và kiểm tra TTR trên 100 token đầu. |
| 2026-11-20 | Antigravity | Hỏi về Pipeline, GroupShuffleSplit, StratifiedGroupKFold, ma trận dense và cách đọc tầm quan trọng đặc trưng. | Tham khảo cách tổ chức ColumnTransformer, chia công ty và chọn tham số trên train. HistGradientBoosting thuộc giai đoạn thử nghiệm. Q6 phiên bản cũ (đoán `job_level`) đã được thay thế, xem mục cuối. |
| 2026-11-27 | ChatGPT | Kiểm tra phép ghép, bootstrap và kết quả Q5 và Q6 (bản cũ). | Công cụ trực tiếp sửa mã, biểu đồ và diễn giải. Thử khóa trùng, thiếu, rỗng, chạy hai notebook trên CSV gốc và cập nhật số liệu README. |
| 2026-11-29 | ChatGPT | Làm rõ câu hỏi Q5, đưa bước suy vai trò và xử lý quốc gia khuyết vào Pipeline Q6 (bản cũ). | Công cụ chỉnh câu hỏi và Pipeline, kiểm tra đầu vào thô cùng cách xử lý tiêu đề hoặc quốc gia khuyết. Việc chọn tham số vẫn dùng CV trên train và chia theo công ty. |

## Tài liệu và kiểm tra toàn bài

Các yêu cầu dưới đây do Tuấn, Phúc và Tân gửi và liên quan đến nhiều phần bài làm.

| Ngày | Công cụ | Nội dung đã hỏi / yêu cầu | Cách sử dụng, chỉnh sửa và kiểm chứng |
|---|---|---|---|
| 2026-11-29 | ChatGPT | Đối chiếu bản hiện có với các mục 3.1-3.5 của đề. | Công cụ đọc đề, README, các notebook và mã dùng chung để kiểm tra phần còn thiếu. Các thay đổi phân tích được ghi tại mục của người phụ trách ở trên. |
| 2026-11-29 | ChatGPT | Tạo notebook tổng kết và kiểm tra cách diễn đạt, liên kết. | Công cụ chuyển nội dung tổng kết từ README sang `04_summary_and_reflection.ipynb`, đối chiếu số liệu với kết quả lưu và kiểm tra liên kết. |
| 2026-11-29 | ChatGPT | Hoàn thiện hướng dẫn chạy, thông tin phê duyệt dataset và phiên bản dữ liệu, thư viện. | Công cụ ghi xác nhận phê duyệt theo thông tin Tuấn cung cấp, bổ sung thứ tự chạy notebook, cố định dataset phiên bản 2 và các thư viện trực tiếp theo môi trường đã kiểm chứng. |

## Làm lại Q6 và hoàn thiện báo cáo (2026-12-20)

Phụ trách chính: Nguyễn Lê Anh Tuấn (Q6 mới) và cả nhóm (rà soát văn phong, tài liệu nộp cuối). Q6 cũ (đoán `job_level` từ kỹ năng) có kết quả yếu nên được thay bằng Q6 mới (đoán tin yêu cầu tối đa 2 năm kinh nghiệm).

| Ngày | Công cụ | Nội dung đã hỏi / yêu cầu | Cách sử dụng, chỉnh sửa và kiểm chứng |
|---|---|---|---|
| 2026-12-20 | Codex | Kiểm tra lại phần chữ của notebook 01, Q1, Q2, Q3, Q4, Q5 cho tự nhiên hơn và đúng số liệu. | Codex chỉ sửa ô Markdown, chú thích và chuỗi in; không đổi logic hay số tính toán. |
| 2026-12-20 | Codex | Viết lại README, notebook 04 và xóa `src/ml_utils.py` cùng hàm `extract_years_experience` cũ không còn dùng. | Số liệu trong README đối chiếu với đầu ra đã lưu của notebook. |
| 2026-12-20 | Antigravity | Kiểm tra chéo 8 notebook trong repo, chuẩn hóa ký hiệu (mũi tên, dấu trừ Unicode, dấu gạch ngang dài) và cụm từ dịch sát; hỗ trợ khung bản thảo phản ánh cá nhân và chuẩn hóa `LLM_USAGE.md`. | Chỉnh sửa `src/data_loader.py`, `README.md`, `LLM_USAGE.md` và 7 notebook; chạy lại 6 notebook có sửa chuỗi in/biểu đồ trong môi trường `csc17104-project`. Xác nhận 8/8 notebook không có lỗi, thứ tự thực thi tuần tự và không còn ký hiệu thừa. |
