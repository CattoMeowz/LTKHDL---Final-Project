# CSC17104 Final Project: Kỹ năng và cơ hội việc làm ngành khoa học dữ liệu

## 1. Thành viên nhóm

| Họ và tên | MSSV | Phụ trách | GitHub |
|---|---|---|---|
| Nguyễn Lê Anh Tuấn | 24120153 | Q5 (không ML), Q6 (ML), mã dùng chung | `@CattoMeowz` |
| Võ Hoàng Phúc | 24120123 | Q1 (không ML), Q2 (ML), mục 3.1 thu thập dữ liệu | `@DoranUwU` |
| Nguyễn Đức Duy Tân | 24120135 | Q3, Q4 (không ML), mục 3.2 khám phá dữ liệu | `@zetomis` |

Repo: https://github.com/CattoMeowz/LTKHDL---Final-Project

---

## 2. Phân công và danh sách câu hỏi

Sáu câu hỏi, mỗi người hai câu. Q2 và Q6 dùng mô hình học máy.

| Câu | Người phụ trách | Loại | Câu hỏi | Tiêu chí chiều sâu | Notebook |
|:---:|:---|:---:|:---|:---:|:---|
| Q1 | Võ Hoàng Phúc | Không ML | Sau khi chuẩn hóa vai trò (Data Scientist, Data Engineer, Data Analyst), tỉ trọng kỹ năng mềm trong danh sách kỹ năng khác nhau thế nào giữa ba vai trò, và khác biệt đó có giữ nguyên theo quốc gia và cấp bậc không? | D1, D3, D4, D5, D6 | `notebooks/02_analysis_q1_soft_skills_by_role.ipynb` |
| Q2 | Võ Hoàng Phúc | ML | Từ bộ kỹ năng của một tin, đoán được vai trò (Data Scientist, Data Engineer, Data Analyst) không? Kỹ năng nào phân biệt rõ nhất, và cặp vai trò nào hay bị nhầm? | Đủ 6 yêu cầu ML | `notebooks/03_ml_q2_predict_job_role.ipynb` |
| Q3 | Nguyễn Đức Duy Tân | Không ML | Số mục kỹ năng trên mỗi tin của Mid senior khác Associate bao nhiêu trong từng vai trò, và khác biệt đó có ý nghĩa thống kê và đáng kể về độ lớn không? | D1, D3, D4, D5 | `notebooks/02_analysis_q3_skill_count_by_seniority.ipynb` |
| Q4 | Nguyễn Đức Duy Tân | Không ML | Tỉ lệ tin yêu cầu Python, R, SQL, Power BI, Tableau khác nhau thế nào giữa nhóm công ty đăng ít và đăng nhiều tin? Ưu thế của Python so với R còn giữ khi tách theo vai trò, quốc gia và khi đổi ngưỡng chia nhóm không? | D1, D3, D4, D5, D6 | `notebooks/02_analysis_q4_technology_demand_by_posting_volume.ipynb` |
| Q5 | Nguyễn Lê Anh Tuấn | Không ML | Mô tả dài hơn và đa dạng từ vựng hơn có đi cùng nhiều mục kỹ năng hơn không, và mối liên hệ còn lại gì sau khi tính đến độ dài mô tả? | D1, D3, D4, D5, D6 | `notebooks/02_analysis_q5_description_length_vocabulary_and_skill_count.ipynb` |
| Q6 | Nguyễn Lê Anh Tuấn | ML | Từ kỹ năng, tiêu đề và quốc gia truy vấn, đoán được tin nào yêu cầu tối đa 2 năm kinh nghiệm không, và có tốt hơn nhãn `job_level` của LinkedIn không? | Đủ 6 yêu cầu ML | `notebooks/03_ml_q6_predict_entry_friendly.ipynb` |

---

## 3. Bộ dữ liệu

- **Tên:** [Data Science Job Postings & Skills (2024)](https://www.kaggle.com/datasets/asaniczka/data-science-job-postings-and-skills), gồm ba CSV: `job_postings.csv`, `job_skills.csv`, `job_summary.csv`, nối với nhau bằng `job_link`.
- **Tác giả:** `asaniczka` trên Kaggle. Tin gốc đến từ LinkedIn.
- **Phiên bản dùng:** phiên bản 2, ngày 06/02/2024 ([metadata Kaggle](https://www.kaggle.com/api/v1/datasets/view/asaniczka/data-science-job-postings-and-skills)).
- **Giấy phép:** [ODC-By 1.0](https://opendatacommons.org/licenses/by/1-0/). Dùng được kèm ghi nguồn.
- **Duyệt:** giảng viên đã duyệt dataset qua form đăng ký của lớp.
- **Quy mô:** 12.217 tin, tin được ghi nhận từ 12 đến 17/01/2024.

**Các phân tích công khai có sẵn trên dataset này, và điểm khác của nhóm:**
1. [Data Science Job Postings 2024 (Part I)](https://flazoukie.github.io/data-blog/posts/job_postings_analysis_part1.html): khám phá chức danh, công ty, địa điểm. Nhóm không làm lại phần mô tả này.
2. [DATA 607 Project 3 Part 2](https://rstudio-pubs-static.s3.amazonaws.com/1288002_4ef905097534407e8347030a53dac82a.html): thống kê kỹ năng theo chức danh, bang và cấp bậc. Nhóm hỏi về tỉ trọng kỹ năng mềm, kiểm định khác biệt và dự đoán, thay vì đếm tần suất.
3. [Text Clustering & Modelling](https://www.kaggle.com/code/adityalakkad/text-clustering-modelling/log): phân cụm văn bản mô tả bằng BERTopic. Nhóm không phân cụm văn bản.

---

## 4. Cách chạy

```bash
# 1. Tạo môi trường
conda env create -f environment.yml
conda activate csc17104-project

# 2. Tải dữ liệu từ Kaggle
python src/download_data.py

# 3. Mở Jupyter và chạy lần lượt các notebook
jupyter lab
```

Nếu bước tải tự động báo lỗi đăng nhập Kaggle, tải ZIP từ trang dataset (phiên bản 2) và đặt ba tệp `job_postings.csv`, `job_skills.csv`, `job_summary.csv` vào `data/raw/`. Git bỏ qua thư mục này.

Trên Windows, chạy trong Miniconda Prompt hoặc PowerShell đã `conda activate`. Nếu `import numpy` hoặc scikit-learn tự thoát không báo lỗi, thư mục `Library\bin` của môi trường chưa nằm trong PATH; mở bằng Miniconda Prompt sẽ tránh được lỗi này.

Trong JupyterLab, mở từng notebook theo thứ tự dưới đây và chọn **Restart Kernel and Run All Cells**. Notebook Q6 chạy khoảng 4 phút.

1. `notebooks/01_collection_exploration.ipynb`: thu thập và khám phá dữ liệu
2. `notebooks/02_analysis_q1_soft_skills_by_role.ipynb`
3. `notebooks/02_analysis_q3_skill_count_by_seniority.ipynb`
4. `notebooks/02_analysis_q4_technology_demand_by_posting_volume.ipynb`
5. `notebooks/02_analysis_q5_description_length_vocabulary_and_skill_count.ipynb`
6. `notebooks/03_ml_q2_predict_job_role.ipynb`
7. `notebooks/03_ml_q6_predict_entry_friendly.ipynb`
8. `notebooks/04_summary_and_reflection.ipynb`: tổng kết, chỉ có chữ

---

## 5. Kết quả chính

Chi tiết, bảng và biểu đồ nằm trong từng notebook; phần tổng kết đầy đủ ở [notebook 04](notebooks/04_summary_and_reflection.ipynb).

1. **Phát hiện bất ngờ nhất (Q6): nhãn Associate của LinkedIn gần như không cho biết tin yêu cầu ít kinh nghiệm.** Trong 7.058 tin có ghi số năm kinh nghiệm, 986 tin yêu cầu tối đa 2 năm. 81,5% trong số đó mang nhãn *Mid senior* (CI 95% 76,9% đến 85,6%). Ngược lại 68,7% tin *Associate* vẫn đòi từ 3 năm. Trên công ty chưa thấy, nhãn `job_level` đoán tin "tối đa 2 năm" với AUC 0,554, gần ngẫu nhiên, còn Random Forest dùng kỹ năng, tiêu đề và quốc gia đạt AUC 0,880 (cao hơn 0,325, CI 95% 0,247 đến 0,388). Kết quả giữ nguyên khi đổi cách trích số năm và ngưỡng. [Q6](notebooks/03_ml_q6_predict_entry_friendly.ipynb)
2. **Đường vào dễ nhất là Data Analyst (Q6).** Trong tập test, 30,4% tin Data Analyst yêu cầu tối đa 2 năm, so với 9,2% của Data Scientist và 5,3% của Data Engineer. Kỹ năng A/B testing, kiểm định giả thuyết đi cùng tin dễ vào. Scala, Kafka, GCP, Agile đi cùng tin khó vào. [Q6](notebooks/03_ml_q6_predict_entry_friendly.ipynb)
3. **Nhãn cấp bậc cũng không khác nhiều về độ dài danh sách kỹ năng (Q3).** Mid senior nhiều hơn Associate 1,27 mục/tin (CI 95% từ -0,22 đến +2,93, Cohen's *d* = 0,101). Chỉ Data Analyst có CI không chứa 0: +2,52 mục/tin (+1,16 đến +4,09). Cùng với Q6, kết quả này cho thấy nhãn `job_level` mô tả tin kém. [Q3](notebooks/02_analysis_q3_skill_count_by_seniority.ipynb)
4. **Kỹ năng mềm khác nhau giữa ba vai trò (Q1).** Trong 4.821 tin, tỉ trọng kỹ năng mềm trung bình là 5,07% ở Data Analyst, 3,82% ở Data Scientist, 1,83% ở Data Engineer. Thứ hạng giữ nguyên qua ba kiểm tra độ nhạy, trừ tầng truy vấn Australia, nơi Data Scientist đứng trên Data Analyst. [Q1](notebooks/02_analysis_q1_soft_skills_by_role.ipynb)
5. **Python xuất hiện nhiều hơn R (Q4).** 38,94% tin có Python, 12,51% có R, chênh 26,42 điểm phần trăm (CI 95% 22,79 đến 30,73), và Python đứng trước R ở mọi ô phân tầng. Ở nhóm công ty đăng nhiều tin, chênh lệch giảm từ 42,45 xuống 22,43 điểm phần trăm sau khi bỏ công ty đăng trên 100 tin. [Q4](notebooks/02_analysis_q4_technology_demand_by_posting_volume.ipynb)
6. **Độ dài mô tả giải thích phần lớn quan hệ giữa độ đa dạng từ vựng và số kỹ năng (Q5).** Tương quan hạng giữa TTR và số kỹ năng là -0,376, về -0,011 (CI 95% -0,047 đến +0,024) sau khi trừ ảnh hưởng của độ dài. [Q5](notebooks/02_analysis_q5_description_length_vocabulary_and_skill_count.ipynb)
7. **Dự đoán vai trò từ kỹ năng (Q2).** Linear SVM đạt Macro-F1 0,859 trên công ty chưa thấy (baseline 0,223). Data Analyst và Data Scientist là cặp bị nhầm nhiều nhất. [Q2](notebooks/03_ml_q2_predict_job_role.ipynb)

**Giới hạn chung.** Dữ liệu chỉ kéo dài 6 ngày, 84% tin đến từ truy vấn ở Mỹ, và cột `search_country` là nước của truy vấn, không phải nơi làm việc. Danh sách kỹ năng do hệ thống trích tự động từ mô tả, nên số mục kỹ năng phản ánh cả cách trích. Chi tiết từng giới hạn nằm ở cuối mỗi notebook.

---

## 6. Phản ánh cá nhân

### Võ Hoàng Phúc (Q1, Q2)

Khó khăn của về câu hỏi q1, q2 là xác định nhãn vai trò và cách đếm kỹ năng từ văn bản có nhiều cách diễn đạt. Trong đó, truy vấn tìm kiếm có thể chứa tên nghề ngoài ba vai trò nghiên cứu, còn các mục như `communication` và `communication skills` có thể làm thay đổi tỷ trọng kỹ năng mềm. Để giải quyết vấn đề đó, em phân tích đối chiếu truy vấn với chức danh, suy vai trò bằng cụm từ cụ thể, rồi kiểm tra lại kết quả khi đổi từ điển, gộp mục kỹ năng lặp và gộp tin nghi đăng lại.

Ở Q2, mẫu được khử bộ kỹ năng trùng trước khi chia dữ liệu để train và test theo công ty. Cách chia này giúp đánh giá khả năng dự đoán trên tin từ công ty chưa thấy. Phân tích các lỗi Data Analyst–Data Scientist bổ sung cách đọc điểm Macro-F1 bằng nội dung công việc. Bài học từ hai câu này là cần kiểm tra cách tạo nhãn và định nghĩa đại lượng trước khi diễn giải khác biệt giữa các nhóm dữ liệu.

Trong quá trình làm bài, em dùng Antigravity hỗ trợ giải thích ODC-By và thiên lệch thu thập dữ liệu cho mục khám phá dữ liệu. Codex gợi ý cho việc bổ sung và sửa bootstrap của Q1 để đạt kết quả tốt hơn, hỗ trợ thiết kế Pipeline, phân tích lỗi và hệ số của Q2. 

### Nguyễn Đức Duy Tân (Q3, Q4)

Ở mục khám phá dữ liệu (mục 3.2), kiểm tra kỹ giúp mình phát hiện sớm dòng giao diện thừa (`Show more/Show less`), tin nghi đăng lại theo `(job_title, company, job_location)` và phân phối lệch phải của `skill_count`. Sang Q3, do cỡ mẫu giữa hai cấp bậc lệch mạnh (Associate chỉ có 96 tin Data Scientist, 97 tin Data Engineer) và tin cùng công ty dễ lặp mẫu, việc chuyển sang bootstrap theo công ty kèm Cohen's *d* cho thấy chênh lệch toàn mẫu (+1,27 mục/tin, CI 95% từ -0,22 đến +2,93, *d* = +0,101) chưa rõ chiều; chỉ Data Analyst có CI không chứa 0 (+2,52 mục/tin).

Ở Q4, ngoài việc chuẩn hóa kỹ năng để tránh khớp nhầm `r` và gộp `power bi`/`powerbi`, bước kiểm tra độ bền mang lại phát hiện rõ nhất: hiệu Python - R của nhóm Large giảm từ 42,45 xuống 22,43 điểm phần trăm khi bỏ 6 công ty đăng trên 100 tin, về gần mức của Medium và Small. Bài học rút ra là luôn kiểm tra sự chi phối của vài công ty lớn, cỡ mẫu từng tầng và giới hạn đo lường trước khi kết luận.

Mình dùng Antigravity tham khảo Cohen's *d*, bootstrap theo công ty, cách rà tin nghi đăng lại và odds ratio; dùng ChatGPT và Codex rà soát mục 3.2 cùng phần diễn giải Q3, Q4, rồi tự chạy lại notebook trên CSV gốc để đối chiếu số liệu.

### Nguyễn Lê Anh Tuấn (Q5, Q6)

Ở Q5, ban đầu tương quan hạng giữa độ đa dạng từ vựng (TTR) và số mục kỹ năng là -0,376, nhìn qua dễ hiểu nhầm là tin đa dạng từ vựng hơn lại ít kỹ năng hơn. Khi kiểm soát độ dài mô tả (tương quan hạng riêng phần và thử trên cửa sổ 100 token đầu), hệ số giảm về -0,011 (CI 95% chứa 0), cho thấy mối liên hệ ban đầu chỉ là hiệu ứng do độ dài văn bản. Sang Q6, mô hình ban đầu dự đoán `job_level` cho kết quả yếu; sau khi làm lại câu hỏi sang dự đoán tin yêu cầu tối đa 2 năm kinh nghiệm trích từ mô tả (`src/experience.py`), mình thấy rõ nguyên nhân: 81,5% tin đòi tối đa 2 năm vẫn mang nhãn Mid senior, và `job_level` chỉ đạt AUC 0,554 trên công ty chưa thấy so với 0,880 của Random Forest. Đọc mẫu tin trích số năm kinh nghiệm cũng giúp mình thấy giới hạn của regex khi mô tả có nhiều phương án bằng cấp. Mình dùng Antigravity, ChatGPT để tham khảo tổ chức `src/`, thiết kế `Pipeline`/`GroupShuffleSplit`, xây dựng bản Q6 mới và rà soát lại văn phong báo cáo; sau đó tự chạy lại notebook và kiểm tra đối chiếu số liệu cùng mẫu đọc tay.
