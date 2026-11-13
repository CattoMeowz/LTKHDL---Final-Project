# CSC17104 Final Project - Khảo Sát Nhu Cầu Kỹ Năng & Cơ Hội Việc Làm Ngành Khoa Học Dữ Liệu

## 1. Thành Viên Nhóm
| Họ và Tên | MSSV | Vai trò | Email / GitHub |
|---|---|---|---|
| **Nguyễn Lê Anh Tuấn** | **24120153** | Thành viên (Q5 Non-ML, Q6 ML, Kiến trúc hệ thống) | |
| **Võ Hoàng Phúc** | **24120123** | Thành viên (Q1 Non-ML, Q2 ML, Mục 3.1 Data Collection) | |
| **Nguyễn Đức Duy Tân** | **24120135** | Thành viên (Q3 Non-ML, Q4 Non-ML, Mục 3.2 Data Exploration) | |

---

## 2. Bảng Phân Công Nhiệm Vụ & Danh Sách 6 Câu Hỏi Nghiên Cứu
Nhóm thống nhất danh sách 6 câu hỏi nghiên cứu, phân chia đồng đều mỗi thành viên 2 câu (trong đó nhóm có 2 câu hỏi Machine Learning chuyên sâu, vượt yêu cầu tối thiểu của đề bài):

| STT | Thành viên | Loại câu hỏi | Câu hỏi nghiên cứu | Tiêu chí chiều sâu | File Notebook phụ trách |
|:---:|:---|:---:|:---|:---:|:---|
| **Q1** | **Võ Hoàng Phúc** (24120123) | Non-ML | Sau khi chuẩn hóa vai trò (Data Scientist, Data Engineer, Data Analyst), tỷ lệ kỹ năng mềm so với tổng kỹ năng khác nhau thế nào giữa các vai trò, và khác biệt đó có giữ nguyên giữa các quốc gia và các level không? | **D1, D3, D4, D5, D6** | `notebooks/02_analysis_q1_phuc.ipynb` |
| **Q2** | **Võ Hoàng Phúc** (24120123) | **ML** | Từ bộ kỹ năng của một tin tuyển dụng, có thể dự đoán vai trò (Data Scientist, Data Engineer, Data Analyst) không? Kỹ năng nào phân biệt rõ nhất, và cặp vai trò nào dễ bị nhầm nhất? | **Đủ 6 yêu cầu ML** (Multiclass, Anti-leakage, GroupSplit, Pipeline, Tuning, Error, Interpretation) | `notebooks/03_ml_q2_phuc.ipynb` |
| **Q3** | **Nguyễn Đức Duy Tân** (24120135) | Non-ML | Vị trí Mid-Senior yêu cầu số kỹ năng nhiều hơn Associate bao nhiêu, trong từng nhóm vai trò, và độ chênh có ý nghĩa thống kê và đáng kể về độ lớn không? | **D3, D4, D5** (Derived skill_count, Controlling role/country, Bootstrap CI & Cohen's d) | `notebooks/02_analysis_q3_tan.ipynb` |
| **Q4** | **Nguyễn Đức Duy Tân** (24120135) | Non-ML | Tỷ lệ yêu cầu Python, R, SQL, PowerBI, Tableau khác nhau thế nào giữa các phân khúc công ty, và ưu thế của Python so với R có đồng nhất sau khi kiểm soát vai trò hoặc quốc gia, và khi đổi ngưỡng lọc không? | **D1, D4, D5, D6** (Combining data, Controlling confounders, Odds Ratio CI, Robustness check) | `notebooks/02_analysis_q4_tan.ipynb` |
| **Q5** | **Nguyễn Lê Anh Tuấn** (24120153) | Non-ML | Độ dài và độ đa dạng từ vựng của job_summary tương quan thế nào với số kỹ năng được yêu cầu, và nhóm công ty đăng nhiều tin có xu hướng khác không? | **D1, D3, D5, D6** (Combining summary, NLP Type-Token Ratio, Spearman CI, Robustness check) | `notebooks/02_analysis_q5_tuan.ipynb` |
| **Q6** | **Nguyễn Lê Anh Tuấn** (24120153) | **ML** | Từ kỹ năng, vai trò và quốc gia, có dự đoán được job_level (Mid-Senior vs Associate) không, và kỹ năng nào tạo ranh giới rõ nhất giữa hai cấp bậc? | **Đủ 6 yêu cầu ML** (Binary classification, Anti-leakage, GroupSplit, Pipeline, Tuning, Error, Permutation) | `notebooks/03_ml_q6_tuan.ipynb` |

---

## 3. Bộ Dữ Liệu & Khai Báo Tính Trung Thực Học Thuật (Academic Integrity)
- **Tên dataset:** [Data Science Job Postings & Skills (2024)](https://www.kaggle.com/datasets/asaniczka/data-science-job-postings-and-skills)
- **Tác giả:** asaniczka (Kaggle)
- **Bản quyền:** ODC Attribution License (ODC-By).
- **Các nghiên cứu công khai hiện có:**
  1. *EDA Blog Post on Data Science Job Postings* ([flazoukie.github.io](https://flazoukie.github.io/data-blog/posts/job_postings_analysis_part1.html)): Chỉ thống kê tần suất từ khóa đơn lẻ.
  2. *CUNY DATA 607 Project on Job Skills* ([RStudio Pubs](https://rstudio-pubs-static.s3.amazonaws.com/1288002_4ef905097534407e8347030a53dac82a.html)): Phân tích đếm kỹ năng phổ biến đơn giản bằng R.
- **Tính mới và Điểm khác biệt vượt trội của nhóm:**
  - Áp dụng kỹ thuật phân tầng kiểm soát biến gây nhiễu (Confounders: vai trò chuẩn hóa, quốc gia, quy mô công ty).
  - Định lượng độ không chắc chắn bằng khoảng tin cậy Bootstrap 95% và kích thước hiệu ứng (Cohen's d, Odds Ratio), không so sánh trung bình số học đơn thuần.
  - Phân tích NLP kết hợp độ phong phú từ vựng (Type-Token Ratio) từ văn bản mô tả `job_summary`.
  - Triển khai **2 mô hình Machine Learning** hoàn chỉnh tuân thủ nguyên tắc chống rò rỉ dữ liệu (Group-based Split theo công ty, Pipeline chuẩn hóa, Tuning chỉ trên Train, phân tích lỗi Subgroup và diễn giải đặc trưng).

---

## 4. Hướng Dẫn Cài Đặt & Chạy Dự Án (How to Run)
```bash
# 1. Khởi tạo môi trường Conda
conda env create -f environment.yml
conda activate csc17104-project

# 2. Tải dữ liệu từ Kaggle (yêu cầu ~/.kaggle/kaggle.json)
python src/download_data.py

# 3. Mở Jupyter Lab và chạy các notebook theo thứ tự:
jupyter lab
```
Thứ tự chạy các notebook:
1. `notebooks/01_collection_exploration.ipynb` (Khám phá chung)
2. `notebooks/02_analysis_q1_phuc.ipynb` (Phân tích Q1 - Phúc)
3. `notebooks/02_analysis_q3_tan.ipynb` (Phân tích Q3 - Tân)
4. `notebooks/02_analysis_q4_tan.ipynb` (Phân tích Q4 - Tân)
5. `notebooks/02_analysis_q5_tuan.ipynb` (Phân tích Q5 - Tuấn)
6. `notebooks/03_ml_q2_phuc.ipynb` (Machine Learning Q2 - Phúc)
7. `notebooks/03_ml_q6_tuan.ipynb` (Machine Learning Q6 - Tuấn)
