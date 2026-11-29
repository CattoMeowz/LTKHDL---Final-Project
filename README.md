# CSC17104 Final Project - Khảo Sát Nhu Cầu Kỹ Năng & Cơ Hội Việc Làm Ngành Khoa Học Dữ Liệu

## 1. Thành Viên Nhóm
| Họ và Tên | MSSV | Vai trò | Email / GitHub |
|---|---|---|---|
| **Nguyễn Lê Anh Tuấn** | **24120153** | Thành viên (Q5 Non-ML, Q6 ML, Kiến trúc hệ thống) | |
| **Võ Hoàng Phúc** | **24120123** | Thành viên (Q1 Non-ML, Q2 ML, Mục 3.1 Data Collection) | |
| **Nguyễn Đức Duy Tân** | **24120135** | Thành viên (Q3 Non-ML, Q4 Non-ML, Mục 3.2 Data Exploration) | |

---

## 2. Bảng Phân Công Nhiệm Vụ & Danh Sách 6 Câu Hỏi Nghiên Cứu
Nhóm có sáu câu hỏi nghiên cứu, mỗi thành viên phụ trách hai câu. Q2 và Q6 sử dụng mô hình học máy.

| STT | Thành viên | Loại câu hỏi | Câu hỏi nghiên cứu | Tiêu chí chiều sâu | File Notebook phụ trách |
|:---:|:---|:---:|:---|:---:|:---|
| **Q1** | **Võ Hoàng Phúc** (24120123) | Non-ML | Sau khi chuẩn hóa vai trò (Data Scientist, Data Engineer, Data Analyst), tỷ lệ kỹ năng mềm so với tổng kỹ năng khác nhau thế nào giữa các vai trò, và khác biệt đó có giữ nguyên giữa các quốc gia và các level không? | **D1, D3, D4, D5, D6** | `notebooks/02_analysis_q1_soft_skills_by_role.ipynb` |
| **Q2** | **Võ Hoàng Phúc** (24120123) | **ML** | Từ bộ kỹ năng của một tin tuyển dụng, có thể dự đoán vai trò (Data Scientist, Data Engineer, Data Analyst) không? Kỹ năng nào phân biệt rõ nhất, và cặp vai trò nào dễ bị nhầm nhất? | **Đủ 6 yêu cầu ML** (Multiclass, Anti-leakage, GroupSplit, Pipeline, Tuning, Error, Interpretation) | `notebooks/03_ml_q2_predict_job_role.ipynb` |
| **Q3** | **Nguyễn Đức Duy Tân** (24120135) | Non-ML | Số mục kỹ năng phân biệt trên mỗi tin chênh lệch bao nhiêu và theo chiều nào giữa Mid senior và Associate trong từng vai trò? Độ chênh có ý nghĩa thống kê và đáng kể về độ lớn không? | **D1, D3, D4, D5** (Ghép dữ liệu, số mục phân biệt, phân tầng, CI theo công ty và Cohen’s d) | `notebooks/02_analysis_q3_skill_count_by_seniority.ipynb` |
| **Q4** | **Nguyễn Đức Duy Tân** (24120135) | Non-ML | Tỷ lệ yêu cầu Python, R, SQL, PowerBI, Tableau khác nhau thế nào giữa các phân khúc công ty, và ưu thế của Python so với R có đồng nhất khi phân tầng theo vai trò hoặc quốc gia truy vấn và khi đổi ngưỡng chia nhóm theo số tin đăng không? | **D1, D3, D4, D5, D6** (Ghép dữ liệu, chỉ báo công nghệ, phân tầng, CI theo công ty, kiểm tra độ nhạy) | `notebooks/02_analysis_q4_technology_demand_by_posting_volume.ipynb` |
| **Q5** | **Nguyễn Lê Anh Tuấn** (24120153) | Non-ML | Độ dài và độ đa dạng từ vựng của mô tả tin tuyển dụng liên hệ thế nào với số mục kỹ năng trích xuất? Độ dài, số mục kỹ năng và tương quan độ dài–số mục khác nhau thế nào giữa nhóm công ty đăng nhiều và đăng ít? | **D1, D3, D4, D5, D6** (Ghép dữ liệu, TTR, điều chỉnh theo độ dài, bootstrap theo công ty, kiểm tra độ bền) | `notebooks/02_analysis_q5_description_length_vocabulary_and_skill_count.ipynb` |
| **Q6** | **Nguyễn Lê Anh Tuấn** (24120153) | **ML** | Từ kỹ năng, vai trò và quốc gia, có dự đoán được job_level (Mid-Senior vs Associate) không, và kỹ năng nào tạo ranh giới rõ nhất giữa hai cấp bậc? | **Đủ 6 yêu cầu ML** (Binary classification, Anti-leakage, GroupSplit, Pipeline, Tuning, Error, Permutation) | `notebooks/03_ml_q6_predict_job_seniority.ipynb` |

---

## 3. Bộ Dữ Liệu & Khai Báo Tính Trung Thực Học Thuật (Academic Integrity)
- **Tên dataset:** [Data Science Job Postings & Skills (2024)](https://www.kaggle.com/datasets/asaniczka/data-science-job-postings-and-skills)
- **Tác giả bộ dữ liệu:** `asaniczka` (Kaggle). Tin tuyển dụng gốc đến từ LinkedIn.
- **Phiên bản sử dụng:** Phiên bản 2, ngày 06/02/2024 theo [metadata Kaggle](https://www.kaggle.com/api/v1/datasets/view/asaniczka/data-science-job-postings-and-skills).
- **Phê duyệt dataset.** Bộ dữ liệu đã được giảng viên duyệt qua form đăng ký dataset của lớp, theo xác nhận của nhóm.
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
Bảy notebook đầu đọc dữ liệu gốc. Đọc notebook tổng kết ở cuối danh sách.
1. `notebooks/01_collection_exploration.ipynb` (Khám phá chung)
2. `notebooks/02_analysis_q1_soft_skills_by_role.ipynb` (Phân tích Q1 - Phúc)
3. `notebooks/02_analysis_q3_skill_count_by_seniority.ipynb` (Phân tích Q3 - Tân)
4. `notebooks/02_analysis_q4_technology_demand_by_posting_volume.ipynb` (Phân tích Q4 - Tân)
5. `notebooks/02_analysis_q5_description_length_vocabulary_and_skill_count.ipynb` (Phân tích Q5 - Tuấn)
6. `notebooks/03_ml_q2_predict_job_role.ipynb` (Machine Learning Q2 - Phúc)
7. `notebooks/03_ml_q6_predict_job_seniority.ipynb` (Machine Learning Q6 - Tuấn)
8. `notebooks/04_summary_and_reflection.ipynb` (Tổng kết, chỉ gồm Markdown)

`src/download_data.py` tải cố định phiên bản 2. Khi tải thủ công, chọn cùng phiên bản trên Kaggle. `environment.yml` cố định các phiên bản Python và thư viện trực tiếp đã được kiểm chứng trên Windows. Các phụ thuộc gián tiếp vẫn do Conda và pip giải quyết.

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

**Dự thảo chờ từng thành viên xác nhận.** Các đoạn dưới đây được tổng hợp từ notebook và nhật ký LLM. Mỗi người cần sửa theo trải nghiệm thực tế và phần việc mình trực tiếp thực hiện trước khi nộp.

#### Võ Hoàng Phúc · Q1 và Q2

Khó khăn của Q1–Q2 là xác định nhãn vai trò và cách đếm kỹ năng từ văn bản có nhiều biến thể. Truy vấn tìm kiếm có thể chứa tên nghề ngoài ba vai trò nghiên cứu, còn các mục như `communication` và `communication skills` có thể làm thay đổi tỷ trọng kỹ năng mềm. Bản phân tích đối chiếu truy vấn với chức danh, suy vai trò bằng cụm từ cụ thể, rồi kiểm tra lại kết quả khi đổi từ điển, gộp mục kỹ năng lặp và gộp tin nghi đăng lại.

Ở Q2, việc tách công ty và bộ kỹ năng trùng giữa train và test giúp đánh giá khả năng dự đoán trên tin từ công ty chưa thấy. Phân tích các lỗi Data Analyst–Data Scientist bổ sung cách đọc điểm Macro-F1 bằng nội dung công việc. Bài học từ hai câu là cần kiểm tra cách tạo nhãn và định nghĩa đại lượng trước khi diễn giải khác biệt giữa các nhóm.

Nhật ký ghi nhận việc tham khảo Antigravity về ODC-By và thiên lệch khi thu thập dữ liệu. Các lượt rà soát chung bằng ChatGPT có phần trực tiếp sửa Q1–Q2, phương pháp và diễn giải. Phản ánh cuối cần ghi rõ phần nào đã được Phúc tự chạy, kiểm tra hoặc thực hiện lại sau hỗ trợ này.

#### Nguyễn Đức Duy Tân · Q3 và Q4

Q3–Q4 cần xử lý sự phụ thuộc giữa nhiều tin cùng công ty. Với Q3, chênh lệch gộp giữa hai cấp bậc thay đổi khi xét từng vai trò. Với Q4, Python và R có thể cùng xuất hiện trong một tin, còn các tài khoản đăng nhiều đóng góp phần lớn số tin của một số nhóm. Bản phân tích vì vậy dùng bootstrap theo công ty, báo cả độ lớn chênh lệch lẫn khoảng tin cậy, và giữ hai chỉ báo Python–R cùng nhau trong mỗi lần lấy mẫu.

Việc so sánh theo vai trò, quốc gia truy vấn và các ngưỡng nhóm đăng tin giúp kiểm tra kết luận phụ thuộc vào cơ cấu mẫu đến đâu. Khi loại công ty có hơn 100 tin, chênh lệch Python–R của nhóm đăng nhiều giảm rõ. Bài học rút ra là một chênh lệch toàn mẫu cần được đọc cùng đơn vị quan sát, cỡ mẫu và kết quả phân tầng.

Nhật ký ghi nhận việc hỏi Antigravity về Cohen’s d, bootstrap, odds ratio, kiểm tra trùng và ngoại lai. Phương pháp hiện tại đã được sửa trong các lượt rà soát chung bằng ChatGPT. Phản ánh cuối cần phân biệt các cách đã thử trước đây với phương pháp đang nộp và xác nhận phần Tân đã trực tiếp kiểm chứng.

#### Nguyễn Lê Anh Tuấn · Q5 và Q6

Khó khăn của Q5 là phân biệt mối liên hệ giữa TTR và số mục kỹ năng với ảnh hưởng của độ dài mô tả. Bản phân tích làm sạch dòng giao diện, đếm số token, tính tương quan hạng riêng phần theo độ dài và kiểm tra TTR trên 100 token đầu của cùng tập tin. Hệ số thay đổi từ −0,376 xuống −0,011 sau khi xét độ dài, cho thấy việc định nghĩa biến đo ảnh hưởng lớn đến kết luận.

Ở Q6, lớp Associate ít xuất hiện nên accuracy có thể che các lỗi quan trọng. Bản phân tích so sánh hai mô hình với baseline, chọn tham số bằng CV theo công ty trên train, rồi xem precision, recall và ví dụ dự đoán sai. Bài học từ hai câu là cần đối chiếu kết quả với cách tạo đặc trưng và mục đích sử dụng. Mô hình cấp bậc có nhiều ca báo nhầm, nên kết quả hiện tại cần được người đọc rà lại theo từng tin.

Nhật ký ghi nhận việc dùng Antigravity để tìm hiểu phương pháp và tổ chức dự án. ChatGPT đã trực tiếp hỗ trợ sửa mã, biểu đồ, phương pháp, diễn giải và tài liệu của Q5–Q6, cùng các bước rà soát tích hợp. Phản ánh cuối cần bổ sung những kiểm tra Tuấn thực sự tự làm và cách xử lý lại các phần được công cụ hỗ trợ theo quy định của đề.
