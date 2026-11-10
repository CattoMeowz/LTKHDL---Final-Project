# CSC17104 Final Project - Phân Tích Kỹ Năng và Cơ Hội Việc Làm Ngành Khoa Học Dữ Liệu

## 1. Thông Tin Nhóm
| Họ và Tên | MSSV | Vai trò | Email / GitHub |
|---|---|---|---|
| **Nguyễn Lê Anh Tuấn** | **24120153** | **Nhóm trưởng** (Q5, Q6 ML, Kiến trúc hệ thống) | |
| **Võ Hoàng Phúc** | **24120123** | Thành viên (Q1, Q2, Mục 3.1 Data Collection) | |
| **Nguyễn Đức Duy Tân** | **24120135** | Thành viên (Q3, Q4, Mục 3.2 Data Exploration) | |

---

## 2. Phân Công Trách Nhiệm Câu Hỏi (Question Ownership)
| STT | Câu hỏi nghiên cứu | Tiêu chí chiều sâu | Chủ sở hữu | File đảm nhiệm |
|---|---|---|---|---|
| **Q1** | Sự khác biệt về xác suất yêu cầu các kỹ năng cốt lõi giữa Mid-Senior và Associate sau khi kiểm soát vai trò và quốc gia? | D1, D3, D4, D5 | Võ Hoàng Phúc | `02_analysis_q1_q2.ipynb` |
| **Q2** | Hồ sơ kỹ năng Top-N của các quốc gia phân hóa hay hội tụ, và kết luận có vững chắc khi thay đổi ngưỡng N? | D2, D5, D6 | Võ Hoàng Phúc | `02_analysis_q1_q2.ipynb` |
| **Q3** | Những cặp kỹ năng nào có độ kết hợp (Lift) cao nhất, và cấu trúc gói kỹ năng khác biệt thế nào giữa các vai trò? | D2, D3, D4, D5, D6 | Nguyễn Đức Duy Tân | `02_analysis_q3_q4.ipynb` |
| **Q4** | Số năm kinh nghiệm yêu cầu trích xuất bằng Regex phân bố thế nào theo cấp bậc và vai trò? | D1, D3, D4, D5, D6 | Nguyễn Đức Duy Tân | `02_analysis_q3_q4.ipynb` |
| **Q5** | Tỷ lệ làm việc Remote/Hybrid/Onsite theo quy mô công ty và cấp bậc sau khi kiểm soát quốc gia? | D3, D4, D5, D6 | Nguyễn Lê Anh Tuấn | `02_analysis_q5.ipynb` |
| **Q6** | **[ML]** Dự đoán cấp bậc vị trí (`job_level`: Associate vs Mid-Senior) từ bộ kỹ năng và thông tin việc làm? | GroupSplit, Pipeline, Tuning, Error, Permutation | Nguyễn Lê Anh Tuấn | `03_ml_question.ipynb` |

---

## 3. Bộ Dữ Liệu & Khai Báo Nghiên Cứu Có Sẵn (Academic Integrity)
- **Tên dataset:** [Data Science Job Postings & Skills (2024)](https://www.kaggle.com/datasets/asaniczka/data-science-job-postings-and-skills)
- **Tác giả:** asaniczka (Kaggle)
- **Bản quyền:** ODC Attribution License (ODC-By) - Cho phép sử dụng và biến đổi với điều kiện ghi nhận nguồn.
- **Các nghiên cứu công khai hiện có:**
  1. *EDA Blog Post on Data Science Job Postings* ([flazoukie.github.io](https://flazoukie.github.io/data-blog/posts/job_postings_analysis_part1.html)): Phân tích tần số từ khóa đơn giản.
  2. *CUNY DATA 607 Project on Job Skills* ([RStudio Pubs](https://rstudio-pubs-static.s3.amazonaws.com/1288002_4ef905097534407e8347030a53dac82a.html)): Đếm tần số kỹ năng phổ biến.
- **Điểm khác biệt và đóng góp mới của nhóm:**
  - Nhóm kiểm soát chặt chẽ các biến gây nhiễu (Confounders: vai trò `search_position`, quốc gia, quy mô công ty).
  - Áp dụng kiểm định thống kê và khoảng tin cậy (Bootstrap 95% CI, Permutation Test) thay vì chỉ so sánh trung bình số học đơn thuần.
  - Xây dựng mô hình Machine Learning chống rò rỉ dữ liệu (Group-based Split theo công ty, Pipeline chuẩn hóa) kèm phân tích lỗi chuyên sâu và giải thích tính năng (Permutation Importance).

---

## 4. Hướng Dẫn Cài Đặt & Tái Lập (How to Run)
```bash
# 1. Khởi tạo và kích hoạt môi trường conda
conda env create -f environment.yml
conda activate csc17104-project

# 2. Tải dữ liệu từ Kaggle (yêu cầu ~/.kaggle/kaggle.json)
python src/download_data.py

# 3. Mở Jupyter Lab và chạy theo thứ tự
jupyter lab
# Thứ tự:
# 1. notebooks/01_collection_exploration.ipynb
# 2. notebooks/02_analysis_q1_q2.ipynb
# 3. notebooks/02_analysis_q3_q4.ipynb
# 4. notebooks/02_analysis_q5.ipynb
# 5. notebooks/03_ml_question.ipynb
```
