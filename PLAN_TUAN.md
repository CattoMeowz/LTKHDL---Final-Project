# Kế hoạch cá nhân – Nguyễn Lê Anh Tuấn (24120153)

> **Nhánh làm việc:** `feat/tuan-q5-q6`
> **Notebook phụ trách:**
> - `notebooks/02_analysis_q5_tuan.ipynb` → Q5 (Non-ML)
> - `notebooks/03_ml_q6_tuan.ipynb` → Q6 (ML)
>
> **Module dùng chung do Tuấn viết:**
> - `src/text_processing.py` → hàm `extract_nlp_metrics()` cho Q5
> - `src/ml_utils.py` → hàm `evaluate_binary()`, `plot_top_features()` cho Q6

---

## Quy tắc bắt buộc (đọc trước khi code)

- **Mỗi bước lọc/merge dữ liệu** phải in số dòng trước và sau: `print(f"Shape: {df.shape}")`
- **Mỗi câu hỏi** cần ≥ 2 biểu đồ, có đầy đủ: *title, tên trục kèm đơn vị, legend*
- Giải thích bằng Markdown TRƯỚC khi viết code cell
- Câu trả lời phải có số liệu cụ thể (%, giá trị tuyệt đối, p-value, CI)
- Mọi lần dùng AI tra cứu → ghi vào `LLM_USAGE.md`

---

## Q5 – Non-ML (Notebook: `02_analysis_q5_tuan.ipynb`)

> **Câu hỏi:** Độ dài và độ đa dạng từ vựng của `job_summary` tương quan thế nào với số kỹ năng được yêu cầu, và nhóm công ty đăng nhiều tin có xu hướng khác không?

**Tiêu chí chiều sâu: D1 + D3 + D5 + D6**

### CHECKLIST Q5

- [x] **[D1] Load & Merge** – Ghép `job_summary.csv` + `job_skills.csv` + `job_postings.csv` qua `job_link`, báo cáo số dòng trước/sau, kiểm tra key không khớp (đạt 100% 12.217 dòng khớp)
- [x] **[D3] Trích xuất biến NLP mới** – Tạo 3 cột mới:
  - `word_count` – Tổng số từ trong job_summary
  - `unique_words` – Số từ vựng độc nhất
  - `ttr` – Type-Token Ratio = `unique_words / word_count` (độ đa dạng từ vựng)
- [x] **[D3] Trích xuất biến kỹ năng** – Đếm số kỹ năng mỗi tin: cột `skill_count`
- [x] **[D3] Tạo biến phân khúc công ty** – Nhóm công ty theo số lượng tin đã đăng:
  - `Large` ≥ 50 tin (2.224 tin), `Medium` 10–49 tin (3.217 tin), `Small` < 10 tin (6.771 tin) → cột `company_tier`
- [x] **[D5] Tính tương quan + khoảng tin cậy** – Dùng **Spearman correlation**:
  - Cặp 1: `word_count` ~ `skill_count` (rho = 0.4465, 95% Bootstrap CI: [0.4328, 0.4605], p < 0.001)
  - Cặp 2: `ttr` ~ `skill_count` (rho = -0.3753, 95% Bootstrap CI: [-0.3898, -0.3607], p < 0.001)
- [x] **[D5] Kiểm định** – Kruskal-Wallis (H = 79.40, p < 0.001) và Mann-Whitney U test (Large vs Small, U = 8.353.117, p < 0.001) xác nhận công ty lớn yêu cầu nhiều kỹ năng hơn có ý nghĩa thống kê
- [x] **[D6] Robustness check** – Kiểm tra độ ổn định:
  - Pearson: r(word_count, skill_count) = 0.3849, r(ttr, skill_count) = -0.3466 (đồng nhất về dấu và chiều tương quan)
  - Cắt tỉa outlier độ dài [50, 1.502 từ] (N = 12.037): rho(word_count, skill_count) = 0.4367, rho(ttr, skill_count) = -0.3634 (kết luận bền vững)
- [x] **Biểu đồ 1** – Scatter plot `word_count` vs `skill_count`, tô màu theo `company_tier`, thêm đường hồi quy và hộp chú thích thống kê
- [x] **Biểu đồ 2** – Scatter plot `ttr` vs `skill_count`, thêm đường hồi quy và hộp chú thích thống kê
- [x] **Biểu đồ 3** – Boxplot so sánh phân bố `skill_count` và `word_count` theo 3 nhóm `company_tier` kèm kết quả kiểm định phi tham số
- [x] **Viết kết luận** – Hoàn thiện 4 mục: Trả lời định lượng, Ý nghĩa thực tiễn, Phát hiện bất ngờ (Định luật Heaps), và Hạn chế nghiên cứu

---

## Q6 – Machine Learning (Notebook: `03_ml_q6_tuan.ipynb`)

> **Câu hỏi:** Từ kỹ năng, vai trò và quốc gia, có dự đoán được `job_level` (Mid-Senior vs Associate) không, và kỹ năng nào tạo ranh giới rõ nhất giữa hai cấp bậc?

**Đủ 6 yêu cầu ML của đề bài**

### CHECKLIST Q6

#### Phần 1 – Chuẩn bị & Chống Data Leakage

- [x] **Xác định Target** – Target nhị phân: `Associate` (1.298 mẫu, 10.62%) vs `Mid senior` (10.919 mẫu, 89.38%); tỷ lệ mất cân bằng ~8.4:1.
- [x] **Liệt kê cột loại bỏ (Anti-Leakage)** – Dạng bảng Markdown, loại bỏ `job_title` (direct leak), `job_summary` (indirect leak), `job_link` (ID), `first_seen` (timestamp).
- [x] **Feature set cuối** – `job_skills` (TF-IDF 250 n-grams), `standardized_role` (từ `search_position` qua `standardize_role()`), `search_country` (OHE), `job_type` (OHE).

#### Phần 2 – Chia dữ liệu

- [x] **GroupShuffleSplit theo `company`** – test_size=0.20, random_state=42.
- [x] **Báo cáo** – Train: 9.204 dòng (3.157 công ty, 11.3% Associate); Test: 3.013 dòng (908 công ty, 8.5% Associate). Khẳng định không có công ty nào bị rò rỉ (`assert len(overlap) == 0`).

#### Phần 3 – Xây dựng Pipeline (toàn bộ preprocessing trong Pipeline)

- [x] **DummyClassifier** (strategy='most_frequent') → baseline ngây thơ.
- [x] **Pipeline Logistic Regression:** `ColumnTransformer(sparse_threshold=0)` + `LogisticRegression(class_weight='balanced')`.
- [x] **Pipeline HistGradientBoosting:** `ColumnTransformer(sparse_threshold=0)` + `HistGradientBoostingClassifier(class_weight='balanced')`.
- [x] **Mọi bước** (imputation, encoding, vectorization) nằm hoàn toàn **BÊN TRONG** `Pipeline`.

#### Phần 4 – Tuning & Đánh giá

- [x] **GridSearchCV** chỉ trên **tập train**, dùng `StratifiedGroupKFold(n_splits=5)`, scoring=`'f1_macro'`.
- [x] **Biện minh metric** – Giải thích chi tiết vì sao không dùng Accuracy (Dummy đạt 89.4% nhưng F1 Associate = 0); chọn Macro-F1 và PR-AUC.
- [x] **Đánh giá ĐÚNG 1 LẦN** trên test set.
- [x] **Bảng so sánh kết quả:**
  - Baseline DummyClassifier: Macro-F1 = 0.4779, PR-AUC = 0.9154, Accuracy = 0.9154 (F1 Associate = 0.0000).
  - LogisticRegression (Tuned): Macro-F1 = 0.5339, PR-AUC = 0.9595, ROC-AUC = 0.6957, F1 Associate = 0.2411, Recall Associate = 0.5294.
  - HistGradientBoosting (Tuned): Macro-F1 = 0.5508, PR-AUC = 0.9580, ROC-AUC = 0.6906, F1 Associate = 0.2333, Recall Associate = 0.4039.

#### Phần 5 – Phân tích lỗi (Error Analysis)

- [x] **Confusion Matrix** – Vẽ ma trận nhầm lẫn cho cả 3 mô hình, lưu tại `reports/figures/confusion_matrices_q6.png`.
- [x] **Subgroup Analysis** – Tính Macro-F1 riêng cho từng:
  - Từng `standardized_role`: Other (0.5634), Data Analyst (0.5008), Data Engineer (0.4719), Data Scientist (0.4545).
  - Từng `search_country`: United States (0.5641), Canada (0.4923), United Kingdom (0.4615), Australia (0.4464).
- [x] **Trích xuất 5 mẫu False Positive và 5 mẫu False Negative** kèm `job_title`, `company`, `job_skills` và giải thích định tính nguyên nhân thất bại.

#### Phần 6 – Diễn giải (Interpretation)

- [x] **Permutation Feature Importance** – 10 lần lặp trên tập test; Top đặc trưng: `standardized_role_Other`, `troubleshooting`, `microsoft`, `data`, `statistical`, `search_country_United States`.
- [x] **Hệ số hồi quy phân định ranh giới:**
  - Kỹ năng kéo về **Mid-Senior** ($>0$): `laboratory` (+1.51), `ml` (+1.13), `leadership` (+1.02), `agile` (+0.87), `testing` (+0.86), `statistical` (+0.86).
  - Kỹ năng kéo về **Associate** ($<0$): `excel` (-1.63), `infrastructure` (-1.04), `server` (-0.99), `microsoft` (-0.91), `troubleshooting` (-0.81).
- [x] **Biểu đồ trực quan hóa** – Lưu tại `reports/figures/boundary_skills_q6.png` và `reports/figures/pr_curve_q6.png`.
- [x] **Trả lời câu hỏi gốc & Kết luận thực tiễn** – Trình bày đầy đủ trong notebook và kế hoạch.

---

## Lịch làm việc gợi ý (tự điều chỉnh theo deadline)

| Giai đoạn | Việc làm | Output |
|---|---|---|
| **Ngày 1** | Tải data, kiểm tra 3 file bằng `.info()` và `.head()`, ghi 3-5 quan sát vào nhóm chat | Hiểu rõ cột nào có giá trị, cột nào missing nhiều |
| **Ngày 2–3** | Làm Q5: Merge, trích NLP metrics, vẽ 2 scatter plots, tính Spearman + CI | Notebook Q5 chạy được từ đầu đến cuối |
| **Ngày 4–5** | Làm Q6 phần 1–3: Chuẩn bị data, GroupSplit, dựng 3 Pipelines | 3 mô hình đã fit được trên train |
| **Ngày 6** | Q6 phần 4–5: Tuning, Test một lần, Error Analysis, Subgroup | Bảng so sánh mô hình + Confusion Matrix |
| **Ngày 7** | Q6 phần 6: Permutation Importance + Kết luận + Viết Individual Reflection | Notebook Q6 hoàn chỉnh |
| **Cuối** | Mở Pull Request → merge vào main | Góp phần vào slide + Key Findings |

---

## Phần Individual Reflection (viết sau khi hoàn thành)

> *Viết hoàn toàn theo lời của bản thân, không nhờ AI.*

Trả lời các câu hỏi sau (gợi ý, khoảng 200–400 từ):
1. Khó khăn kỹ thuật lớn nhất bạn gặp trong Q5 hoặc Q6 là gì? Bạn đã vượt qua như thế nào?
2. Có phát hiện nào từ dữ liệu làm bạn bất ngờ không?
3. Nhìn lại, bạn sẽ làm gì khác nếu có thêm thời gian (ví dụ: thêm biến, thử mô hình khác, lấy thêm data)?
4. Bạn đã học được gì từ việc hợp tác nhóm và sử dụng Git?

---

## Ghi chú kỹ thuật nhanh (copy vào notebook khi cần)

```python
# Load & Merge cho Q5
import sys; sys.path.append('..')
from src.data_loader import load_postings, load_skills, load_summary
from src.text_processing import extract_nlp_metrics, standardize_role

df_post  = load_postings()
df_sk    = load_skills()
df_sum   = load_summary()

# Merge
df = df_post.merge(df_sk, on='job_link', how='inner')
print(f"After merge post+skills: {df.shape}")
df = df.merge(df_sum, on='job_link', how='inner')
print(f"After merge +summary:    {df.shape}")

# Trích NLP metrics
nlp = df['job_summary'].apply(extract_nlp_metrics).apply(pd.Series)
df = pd.concat([df, nlp], axis=1)

# Đếm skill
df['skill_count'] = df['job_skills'].apply(
    lambda s: len([x for x in str(s).split(',') if x.strip()]) if pd.notna(s) else 0
)

# Phân khúc công ty
company_post_counts = df.groupby('company')['job_link'].count()
df['company_tier'] = df['company'].map(company_post_counts).apply(
    lambda n: 'Large' if n >= 50 else ('Medium' if n >= 10 else 'Small')
)
```

```python
# GroupShuffleSplit cho Q6
from sklearn.model_selection import GroupShuffleSplit

gss = GroupShuffleSplit(n_splits=1, test_size=0.20, random_state=42)
train_idx, test_idx = next(gss.split(X, y, groups=df_ml['company']))
X_train, X_test = X.iloc[train_idx], X.iloc[test_idx]
y_train, y_test = y.iloc[train_idx], y.iloc[test_idx]

print(f"Train: {len(X_train)} rows, {df_ml.iloc[train_idx]['company'].nunique()} companies")
print(f"Test:  {len(X_test)} rows,  {df_ml.iloc[test_idx]['company'].nunique()} companies")
print("Label distribution (train):", y_train.value_counts(normalize=True).round(3).to_dict())
```

