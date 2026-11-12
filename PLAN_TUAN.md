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

- [ ] **Xác định Target** – Lọc chỉ giữ 2 nhãn: `Associate` và `Mid-Senior level`; báo cáo số dòng và tỷ lệ từng lớp (mất cân bằng sẽ ảnh hưởng chọn metric)
- [ ] **Liệt kê cột loại bỏ (Anti-Leakage)** – Dạng bảng Markdown, giải thích lý do từng cột:

  | Cột bị loại | Lý do |
  |---|---|
  | `job_title` | Chứa từ khóa 'Senior', 'Associate', 'Lead' → rò rỉ nhãn trực tiếp |
  | `job_summary` | Chứa số năm kinh nghiệm yêu cầu → rò rỉ gián tiếp |
  | `job_link` | Mã định danh, không có giá trị dự đoán |

- [ ] **Feature set cuối** – Chỉ dùng: `job_skills` (vectorize), `search_country`, `job_type`, `standardized_role` (chuẩn hóa từ `search_position` qua hàm `standardize_role()`)

#### Phần 2 – Chia dữ liệu

- [ ] **GroupShuffleSplit theo `company`** – test_size=0.20, random_state=42
- [ ] **Báo cáo** – In ra: số dòng train/test, số công ty trong mỗi tập, tỷ lệ nhãn `Associate` vs `Mid-Senior` ở mỗi tập

#### Phần 3 – Xây dựng Pipeline (toàn bộ preprocessing trong Pipeline)

- [ ] **DummyClassifier** (strategy='most_frequent') → trivial baseline
- [ ] **Pipeline Logistic Regression:**
  ```
  ColumnTransformer([
    ('skills', TfidfVectorizer(max_features=500), 'job_skills'),
    ('cat', OneHotEncoder(handle_unknown='ignore'), ['search_country','job_type','standardized_role'])
  ]) → LogisticRegression(max_iter=1000, C=1.0)
  ```
- [ ] **Pipeline HistGradientBoosting** (tương tự ColumnTransformer + HistGBClassifier)
- [ ] **Mọi bước** (imputation, encoding, vectorization) phải nằm **BÊN TRONG** `Pipeline`, không xử lý ngoài

#### Phần 4 – Tuning & Đánh giá

- [ ] **GridSearchCV** chỉ trên **tập train**, dùng `GroupKFold(n_splits=5)`, scoring=`'f1_macro'`
- [ ] **Biện minh metric** – Giải thích trong Markdown tại sao dùng Macro-F1 và PR-AUC thay vì Accuracy (mất cân bằng lớp)
- [ ] **Fit model tốt nhất** trên toàn bộ train, **đánh giá ĐÚNG 1 LẦN** trên test set
- [ ] **Báo cáo kết quả** – Bảng so sánh: Dummy vs LR vs HistGBM (Macro-F1, PR-AUC, Accuracy)

#### Phần 5 – Phân tích lỗi (Error Analysis)

- [ ] **Confusion Matrix** – Trực quan hóa
- [ ] **Subgroup Analysis** – Tính Macro-F1 riêng cho từng:
  - Từng `standardized_role` (DS / DE / DA)
  - Top 3 `search_country`
- [ ] **Trích xuất 3–5 mẫu dự đoán sai** – Lấy từ test set, in ra job_skills, role, country, nhãn thực, nhãn dự đoán, và phân tích tại sao mô hình sai

#### Phần 6 – Diễn giải (Interpretation)

- [ ] **Permutation Feature Importance** – Chạy trên test set với metric f1_macro
- [ ] **Top 20 features quan trọng nhất** – Vẽ bar chart nằm ngang
- [ ] **Trả lời câu hỏi gốc** – *"Kỹ năng X, Y, Z tạo ranh giới rõ nhất giữa Associate và Mid-Senior..."*
- [ ] **Kết luận thực tiễn** – Checklist kỹ năng mà ứng viên cần bổ sung để vượt ngưỡng Mid-Senior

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

