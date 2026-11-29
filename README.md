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
| **Q1** | **Võ Hoàng Phúc** (24120123) | Non-ML | Sau khi chuẩn hóa vai trò (Data Scientist, Data Engineer, Data Analyst), tỷ lệ kỹ năng mềm so với tổng kỹ năng khác nhau thế nào giữa các vai trò, và khác biệt đó có giữ nguyên giữa các quốc gia và các level không? | **D1, D3, D4, D5, D6** | `notebooks/02_analysis_q1_soft_skills_by_role.ipynb` |
| **Q2** | **Võ Hoàng Phúc** (24120123) | **ML** | Từ bộ kỹ năng của một tin tuyển dụng, có thể dự đoán vai trò (Data Scientist, Data Engineer, Data Analyst) không? Kỹ năng nào phân biệt rõ nhất, và cặp vai trò nào dễ bị nhầm nhất? | **Đủ 6 yêu cầu ML** (Multiclass, Anti-leakage, GroupSplit, Pipeline, Tuning, Error, Interpretation) | `notebooks/03_ml_q2_predict_job_role.ipynb` |
| **Q3** | **Nguyễn Đức Duy Tân** (24120135) | Non-ML | Số mục kỹ năng phân biệt trên mỗi tin chênh lệch bao nhiêu và theo chiều nào giữa Mid senior và Associate trong từng vai trò? Độ chênh có ý nghĩa thống kê và đáng kể về độ lớn không? | **D1, D3, D4, D5** (Ghép dữ liệu, số mục phân biệt, phân tầng, CI theo công ty và Cohen’s d) | `notebooks/02_analysis_q3_skill_count_by_seniority.ipynb` |
| **Q4** | **Nguyễn Đức Duy Tân** (24120135) | Non-ML | Tỷ lệ yêu cầu Python, R, SQL, PowerBI, Tableau khác nhau thế nào giữa các phân khúc công ty, và ưu thế của Python so với R có đồng nhất sau khi kiểm soát vai trò hoặc quốc gia, và khi đổi ngưỡng lọc không? | **D1, D3, D4, D5, D6** (Ghép dữ liệu, chỉ báo công nghệ, phân tầng, CI theo công ty, kiểm tra độ nhạy) | `notebooks/02_analysis_q4_technology_demand_by_posting_volume.ipynb` |
| **Q5** | **Nguyễn Lê Anh Tuấn** (24120153) | Non-ML | Độ dài và độ đa dạng từ vựng của mô tả tin tuyển dụng liên hệ thế nào với số mục kỹ năng trích xuất? Độ dài, số mục kỹ năng và tương quan độ dài–số mục khác nhau thế nào giữa nhóm công ty đăng nhiều và đăng ít? | **D1, D3, D4, D5, D6** (Ghép dữ liệu, TTR, điều chỉnh theo độ dài, bootstrap theo công ty, kiểm tra độ bền) | `notebooks/02_analysis_q5_description_length_vocabulary_and_skill_count.ipynb` |
| **Q6** | **Nguyễn Lê Anh Tuấn** (24120153) | **ML** | Từ kỹ năng, vai trò và quốc gia, có dự đoán được job_level (Mid-Senior vs Associate) không, và kỹ năng nào tạo ranh giới rõ nhất giữa hai cấp bậc? | **Đủ 6 yêu cầu ML** (Binary classification, Anti-leakage, GroupSplit, Pipeline, Tuning, Error, Permutation) | `notebooks/03_ml_q6_predict_job_seniority.ipynb` |

---

## 3. Bộ Dữ Liệu & Khai Báo Tính Trung Thực Học Thuật (Academic Integrity)
- **Tên dataset:** [Data Science Job Postings & Skills (2024)](https://www.kaggle.com/datasets/asaniczka/data-science-job-postings-and-skills)
- **Tác giả bộ dữ liệu:** `asaniczka` (Kaggle). Tin tuyển dụng gốc đến từ LinkedIn.
- **Phiên bản sử dụng:** Phiên bản 2, ngày 06/02/2024 theo [metadata Kaggle](https://www.kaggle.com/api/v1/datasets/view/asaniczka/data-science-job-postings-and-skills).
- **Giấy phép:** [Open Data Commons Attribution License 1.0 (ODC-By)](https://opendatacommons.org/licenses/by/1-0/).
- **Các nghiên cứu công khai hiện có:**
  1. [Data Science Job Postings 2024 (Part I)](https://flazoukie.github.io/data-blog/posts/job_postings_analysis_part1.html) khám phá chức danh, công ty và địa điểm.
  2. [DATA 607 Project 3 Part 2](https://rstudio-pubs-static.s3.amazonaws.com/1288002_4ef905097534407e8347030a53dac82a.html) thống kê kỹ năng theo chức danh, bang và cấp bậc.
  3. [Text Clustering & Modelling](https://www.kaggle.com/code/adityalakkad/text-clustering-modelling/log) phân cụm văn bản mô tả công việc bằng BERTopic.
- **Phạm vi và phương pháp phân tích của nhóm:**
  - Phân tầng theo vai trò suy từ tiêu đề, quốc gia truy vấn hoặc nhóm công ty theo số tin đăng trong mẫu.
  - Báo khoảng tin cậy bootstrap 95% theo công ty cho các chênh lệch và tương quan chính. Q3 báo thêm Cohen’s d.
  - Phân tích NLP kết hợp độ phong phú từ vựng (Type-Token Ratio) từ văn bản mô tả `job_summary`.
  - Q6 so sánh Logistic Regression và Random Forest với baseline, chia theo công ty và chọn mô hình bằng cross-validation trên tập huấn luyện.

---

## 4. Hướng Dẫn Cài Đặt & Chạy Dự Án (How to Run)
```bash
# 1. Khởi tạo môi trường Conda
conda env create -f environment.yml
conda activate csc17104-project

# 2. Tải dữ liệu từ Kaggle
python src/download_data.py

# 3. Mở Jupyter Lab và chạy các notebook theo thứ tự:
jupyter lab
```

Trên Windows, chạy các lệnh từ PowerShell hoặc Miniconda Prompt ở thư mục gốc dự án.
Nếu bước tải tự động gặp lỗi đăng nhập Kaggle, tải tệp ZIP từ trang dataset ở mục 3
và đặt ba CSV sau vào `data/raw/`. Thư mục này được Git bỏ qua.

- `job_postings.csv`
- `job_skills.csv`
- `job_summary.csv`

Trong JupyterLab, mở từng notebook và chọn **Restart Kernel and Run All Cells**.
Các notebook đọc dữ liệu gốc theo thứ tự dưới đây.
1. `notebooks/01_collection_exploration.ipynb` (Khám phá chung)
2. `notebooks/02_analysis_q1_soft_skills_by_role.ipynb` (Phân tích Q1 - Phúc)
3. `notebooks/02_analysis_q3_skill_count_by_seniority.ipynb` (Phân tích Q3 - Tân)
4. `notebooks/02_analysis_q4_technology_demand_by_posting_volume.ipynb` (Phân tích Q4 - Tân)
5. `notebooks/02_analysis_q5_description_length_vocabulary_and_skill_count.ipynb` (Phân tích Q5 - Tuấn)
6. `notebooks/03_ml_q2_predict_job_role.ipynb` (Machine Learning Q2 - Phúc)
7. `notebooks/03_ml_q6_predict_job_seniority.ipynb` (Machine Learning Q6 - Tuấn)

Các hình PNG xuất từ Q6 được lưu trong `data/processed/figures/`.

## 5. Tổng kết và phản ánh (mục 3.5 của đề)

Mở [notebook tổng kết](notebooks/04_summary_and_reflection.ipynb) sau Q1–Q6 để xem các phát hiện, giới hạn và hướng mở rộng. Notebook tổng kết chỉ gồm nội dung đọc.

### 5.1. Kết quả chính

1. **Phát hiện bất ngờ nhất (Q5).** Trên 12.211 tin, mô tả dài hơn có xu hướng đi cùng nhiều mục kỹ năng hơn (Spearman **+0,447**). Tương quan giữa độ đa dạng từ vựng (TTR) và số mục kỹ năng giảm từ **−0,376 xuống −0,011** sau khi xét độ dài mô tả (CI 95% từ **−0,047 đến +0,024**). Trên cùng 11.940 tin có ít nhất 100 token, hệ số này là **−0,340** với TTR toàn văn và **+0,003** với TTR tính trên 100 token đầu. Hai phép kiểm tra đều cho thấy việc xử lý độ dài ảnh hưởng mạnh đến cách đọc tương quan thô. [Q5](notebooks/02_analysis_q5_description_length_vocabulary_and_skill_count.ipynb)
2. **Kỹ năng mềm khác nhau giữa ba vai trò (Q1).** Trong 4.821 tin, tỷ trọng mục kỹ năng mềm trung bình là **5,07%** ở Data Analyst, **3,82%** ở Data Scientist và **1,83%** ở Data Engineer. Thứ hạng toàn mẫu giữ nguyên qua cả ba kiểm tra độ nhạy. Data Scientist đứng trên Data Analyst trong tầng truy vấn Australia, với 121 tin cho cả ba vai trò. [Q1](notebooks/02_analysis_q1_soft_skills_by_role.ipynb)
3. **Chênh lệch số mục kỹ năng theo cấp bậc thay đổi theo vai trò (Q3).** Trung bình Mid senior cao hơn Associate **1,27 mục/tin** trên toàn mẫu (CI 95% từ **−0,22 đến +2,93**, Cohen’s *d* **0,101**). Trong ba vai trò cốt lõi, Data Analyst có chênh lệch **+2,52 mục/tin**, với CI 95% từ **+1,16 đến +4,09**. Hai vai trò còn lại có khoảng tin cậy chứa 0. [Q3](notebooks/02_analysis_q3_skill_count_by_seniority.ipynb)
4. **Python xuất hiện thường xuyên hơn R trong mẫu (Q4).** Tỷ lệ là **38,94%** với Python và **12,51%** với R, chênh **+26,42 điểm phần trăm** (CI 95% từ **+22,79 đến +30,73**). Python vẫn đứng trước R ở 9/9 ô kết hợp ba vai trò trọng tâm với ba nhóm đăng tin và 12/12 ô quốc gia truy vấn × nhóm đăng tin. Trong nhóm đăng ít nhất 50 tin, mức chênh giảm từ **42,45** xuống **22,43 điểm phần trăm** sau khi loại các công ty có hơn 100 tin. [Q4](notebooks/02_analysis_q4_technology_demand_by_posting_volume.ipynb)
5. **Hai bài toán dự đoán cho mức cải thiện khác nhau so với baseline của chính chúng (Q2 và Q6).** Trên các công ty giữ riêng để kiểm tra, Linear SVM dự đoán vai trò đạt Macro-F1 **0,859** (baseline đa số **0,223**). Data Analyst và Data Scientist là cặp bị nhầm nhiều nhất, với 48 lỗi hai chiều trong 796 tin test. Random Forest dự đoán cấp bậc đạt Macro-F1 **0,533** (baseline **0,475**). Với Associate, precision là **15,8%** và recall là **43,5%** tại ngưỡng mặc định. Kết quả Q6 phù hợp để cân nhắc tin nào cần rà lại nhãn và cho thấy rủi ro báo nhầm cao khi tự động gán nhãn. [Q2](notebooks/03_ml_q2_predict_job_role.ipynb) · [Q6](notebooks/03_ml_q6_predict_job_seniority.ipynb)

### 5.2. Giới hạn

- **Dữ liệu.** Nguồn gồm tin LinkedIn được ghi nhận từ 12–17/01/2024. **84,24%** tin gốc đến từ truy vấn tại Mỹ. Quốc gia truy vấn có thể khác nơi làm việc thực tế. Số tin theo tên công ty phản ánh mức độ xuất hiện trong cửa sổ thu thập và có thể chịu ảnh hưởng của đơn vị đăng lại. [Khám phá dữ liệu](notebooks/01_collection_exploration.ipynb)
- **Đo lường và phân tích.** Số mục kỹ năng phụ thuộc vào cách trích xuất từ mô tả. Tỷ trọng kỹ năng mềm phụ thuộc vào từ điển đối chiếu. TTR phụ thuộc độ dài và phép điều chỉnh của Q5 xử lý quan hệ tuyến tính trên thang hạng. Bootstrap theo công ty phản ánh sự phụ thuộc giữa tin cùng công ty. Khác biệt về cơ cấu mẫu và bản đăng chéo giữa các đơn vị vẫn có thể ảnh hưởng đến kết quả. [Q1](notebooks/02_analysis_q1_soft_skills_by_role.ipynb) · [Q4](notebooks/02_analysis_q4_technology_demand_by_posting_volume.ipynb) · [Q5](notebooks/02_analysis_q5_description_length_vocabulary_and_skill_count.ipynb)
- **Phạm vi mô hình.** Q2 đánh giá khả năng dự đoán ba nhãn suy từ tiêu đề. Q6 đánh giá khả năng tái hiện hai nhãn cấp bậc của nguồn, trong đó Associate chỉ chiếm **9,51%** tập test. Chia theo công ty kiểm tra khả năng áp dụng cho công ty chưa thấy trong cùng đợt thu thập. Khả năng áp dụng sang thời điểm, nền tảng hoặc thị trường khác cần dữ liệu kiểm tra riêng. [Q2](notebooks/03_ml_q2_predict_job_role.ipynb) · [Q6](notebooks/03_ml_q6_predict_job_seniority.ipynb)

### 5.3. Hướng mở rộng

1. **Rà nhãn và bản đăng lại trên một mẫu phân tầng.** Đối chiếu vai trò và cấp bậc với tiêu đề cùng mô tả. Kiểm tra riêng nhóm Q2 dễ nhầm và các dự đoán Associate sai ở Q6. Đối chiếu danh sách kỹ năng trích xuất với nội dung gốc để xem những mục nào bị bỏ sót hoặc gộp sai.
2. **Thu thập thêm các đợt dữ liệu và giữ một đợt mới làm tập kiểm tra.** Kiểm tra xu hướng Python–R theo nhóm quốc gia và thời gian. Với Q2 và Q6, cố định pipeline trước khi đánh giá trên đợt sau, rồi báo chỉ số theo vai trò và cấp bậc.
3. **Đo lại độ đa dạng từ vựng trên các đoạn có cùng số token.** Lấy nhiều đoạn cùng độ dài trong từng mô tả để kiểm tra kết quả Q5 khi thành phần văn bản thay đổi. So sánh các hệ số trên cùng tập tin để giữ thành phần mẫu ổn định.

### 5.4. Phản ánh cá nhân

Mỗi thành viên tự viết đoạn của mình. Nêu một khó khăn cụ thể, cách đã xử lý và kiểm tra, điều học được và việc sử dụng LLM thực tế. Đối chiếu phần khai báo với [LLM_USAGE.md](LLM_USAGE.md).

#### Võ Hoàng Phúc · Q1 và Q2

*Chờ Phúc tự viết phản ánh. Gợi ý chọn một việc mình trực tiếp làm ở Q1–Q2, chẳng hạn kiểm tra từ điển kỹ năng mềm hoặc nhãn vai trò từ tiêu đề. Điều gì khó, mình đã thử và kiểm chứng cách xử lý ra sao, và bài học là gì? Nếu dùng LLM, ghi công cụ, nội dung đã hỏi và cách kiểm tra phần áp dụng.*

#### Nguyễn Đức Duy Tân · Q3 và Q4

*Chờ Tân tự viết phản ánh. Gợi ý chọn một việc mình trực tiếp làm ở Q3–Q4, chẳng hạn chọn đại lượng so sánh cấp bậc hoặc kiểm tra ảnh hưởng của nhóm đăng nhiều. Nêu khó khăn, cách kiểm chứng quyết định và điều mình học được. Nếu dùng LLM, ghi công cụ, nội dung đã hỏi và cách kiểm tra phần áp dụng.*

#### Nguyễn Lê Anh Tuấn · Q5 và Q6

*Chờ Tuấn tự viết phản ánh. Gợi ý chọn một việc mình trực tiếp làm ở Q5–Q6, chẳng hạn tách ảnh hưởng của độ dài khỏi TTR hoặc đọc lỗi dự đoán lớp Associate. Nêu vướng mắc, cách kiểm tra và điều mình học được. Đối chiếu nhật ký để mô tả đúng phần LLM giải thích và phần công cụ trực tiếp hỗ trợ sửa.*
