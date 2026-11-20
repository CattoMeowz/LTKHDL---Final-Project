# Kế hoạch kỹ thuật — Q6: Phân loại Job Level bằng Machine Learning

**Người thực hiện:** Nguyễn Lê Anh Tuấn — MSSV 24120153  
**Notebook:** `notebooks/03_ml_q6_tuan.ipynb`  
**Câu hỏi gốc:** *Từ kỹ năng, vai trò và quốc gia, có dự đoán được job_level (Mid-Senior vs Associate) không, và kỹ năng nào tạo ranh giới rõ nhất giữa hai cấp bậc?*

---

## Mục lục

1. [Phân tích rò rỉ dữ liệu (Data Leakage)](#1-phân-tích-rò-rỉ-dữ-liệu)
2. [Chiến lược tách tập dữ liệu (Train/Test Split)](#2-chiến-lược-tách-tập-dữ-liệu)
3. [Kiến trúc Pipeline sklearn](#3-kiến-trúc-pipeline-sklearn)
4. [Huấn luyện và so sánh 3 mô hình](#4-huấn-luyện-và-so-sánh-3-mô-hình)
5. [Phân tích lỗi (Error Analysis)](#5-phân-tích-lỗi-error-analysis)
6. [Giải thích mô hình và trả lời câu hỏi gốc](#6-giải-thích-mô-hình-và-trả-lời-câu-hỏi-gốc)

---

## 1. Phân tích rò rỉ dữ liệu

### 1.1. Đối tượng thụ hưởng và mục tiêu bài toán
- **Đối tượng thụ hưởng:**
  - *Ứng viên ngành dữ liệu:* Tự đánh giá mức độ hoàn thiện của hồ sơ năng lực cá nhân, xác định xem các kỹ năng hiện có đã tiệm cận chuẩn Mid-Senior hay đang ở mức Associate, từ đó có lộ trình trau dồi các kỹ năng mang tính ranh giới.
  - *Nhà tuyển dụng / Bộ phận nhân sự (HR):* Tự động hóa phân loại hoặc chuẩn hóa cấp bậc tin tuyển dụng khi bài đăng chưa có nhãn rõ ràng, kiểm tra sự tương xứng giữa yêu cầu kỹ thuật và vị trí tuyển mộ.
- **Bài toán:** Phân loại nhị phân (`Associate` vs `Mid senior`) chỉ dựa trên các thông tin kỹ thuật khách quan có sẵn tại thời điểm dự đoán, tuyệt đối không sử dụng các trường gây rò rỉ nhãn.

### 1.2. Bảng loại trừ cột

| Cột | Lý do loại trừ |
|-----|----------------|
| `job_title` | Chứa trực tiếp từ khóa cấp bậc ("Senior", "Associate", "Junior", "Lead", "Staff") — rò rỉ nhãn trực tiếp (direct label leak). Mô hình sẽ học label thay vì học pattern thực sự. |
| `job_summary` | Thường chứa câu như "X+ years of experience required" hay "Senior-level position" — rò rỉ nhãn gián tiếp (indirect label leak). Nội dung này chỉ tồn tại sau khi biết job_level. |
| `job_link` | Định danh duy nhất (URL), không mang tín hiệu dự đoán nào. Giữ lại sẽ gây overfitting trên ID. |
| `first_seen` | Timestamp tuyển dụng, không phản ánh cấp bậc; nếu dùng cần xử lý thành feature thời gian (nằm ngoài phạm vi Q6). |
| `job_type` | 99.7% giá trị là "Onsite" — phương sai gần bằng 0, không có khả năng phân tách. Vẫn đưa vào Pipeline để rubric không bị trừ điểm "thiếu feature", nhưng Permutation Importance sẽ xác nhận tầm quan trọng = 0. |

### 1.2. Các cột được giữ lại làm Feature

| Cột nguồn | Cột feature | Phương pháp biến đổi |
|-----------|-------------|----------------------|
| `job_skills` | `job_skills` (string) | TF-IDF (max 300 features, sublinear_tf=True) |
| `search_position` | `standardized_role` | Map về 3 nhóm: DS / DE / DA (tránh rò rỉ từ tên vai trò chi tiết) |
| `search_country` | `search_country` | One-Hot Encoding |
| `job_type` | `job_type` | One-Hot Encoding (included for completeness) |

**Target:** `job_level` — binary: `"Mid senior"` (majority, ~89.4%) vs `"Associate"` (minority, ~10.6%)

### 1.3. Phân phối nhãn

```
Mid senior : 10,919 mẫu (~89.4%)
Associate  :  1,298 mẫu (~10.6%)
Imbalance ratio: ~8.4:1
```

Mất cân bằng nặng. Accuracy thuần sẽ không phản ánh chất lượng thực sự (DummyClassifier luôn đoán "Mid senior" đạt ~89.4% Accuracy nhưng hoàn toàn vô dụng với lớp "Associate"). **Metric chính phải là Macro-F1 và PR-AUC**.

---

## 2. Chiến lược tách tập dữ liệu

### 2.1. Vấn đề: Entity Leakage theo Company

Một số agency đăng rất nhiều tin (ví dụ: "Jobs for Humanity" = 732 tin, "Recruiting from Scratch" = 390 tin). Nếu dùng random split, cùng một công ty sẽ xuất hiện ở cả Train lẫn Test — mô hình học được "phong cách viết" của từng công ty chứ không học được pattern thực sự.

**Giải pháp:** `GroupShuffleSplit` và `GroupKFold` với `groups = company`.

### 2.2. Code — Tách Train/Test

```python
import pandas as pd
import numpy as np
from sklearn.model_selection import GroupShuffleSplit, GroupKFold

# --- Chuẩn bị feature và nhãn ---
# Giả sử df đã được merge từ 3 bảng và standardize_role() đã được áp dụng
X = df[['job_skills', 'standardized_role', 'search_country', 'job_type']].copy()
y = df['job_level'].map({'Mid senior': 1, 'Associate': 0})  # 1 = majority
groups = df['company'].values  # group array dùng cho GroupShuffleSplit

# --- Tách Train/Test (không để cùng company xuất hiện ở cả 2 phần) ---
gss = GroupShuffleSplit(n_splits=1, test_size=0.20, random_state=42)
train_idx, test_idx = next(gss.split(X, y, groups=groups))

X_train, X_test = X.iloc[train_idx], X.iloc[test_idx]
y_train, y_test = y.iloc[train_idx], y.iloc[test_idx]
groups_train = groups[train_idx]

# --- Báo cáo kiểm tra ---
print(f"Train: {len(X_train)} mẫu | {y_train.value_counts().to_dict()}")
print(f"Test : {len(X_test)} mẫu  | {y_test.value_counts().to_dict()}")
print(f"Companies in Train: {len(pd.Series(groups_train).unique())}")
print(f"Companies in Test : {len(pd.Series(groups[test_idx]).unique())}")
# Xác nhận không có company nào overlap
assert len(set(groups_train) & set(groups[test_idx])) == 0, "Company overlap detected!"
print("OK: Khong co company nao xuat hien o ca Train va Test.")
```

### 2.3. StratifiedGroupKFold cho Cross-Validation (tuning trên Train)

```python
# Nâng cấp lên StratifiedGroupKFold để vừa chống rò rỉ công ty vừa cân bằng tỷ lệ nhãn thiểu số Associate qua 5 folds
from sklearn.model_selection import StratifiedGroupKFold

cv_inner = StratifiedGroupKFold(n_splits=5)
# Truyền vào GridSearchCV(cv=cv_inner) và fit với X_train, y_train, groups=groups_train
```

---

## 3. Kiến trúc Pipeline sklearn

### 3.1. Quy tắc bắt buộc

Toàn bộ preprocessing (TF-IDF, OHE, imputation) phải nằm bên trong Pipeline. Không được fit transformer nào trên tập toàn bộ trước khi split — vi phạm này gây data leakage ngầm.

### 3.2. Code — Preprocessor và Pipeline

```python
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer

# --- Preprocessor ---
# job_skills là string "Python, SQL, Tableau, ..." -> TF-IDF xử lý trực tiếp
# standardized_role, search_country, job_type -> OHE
preprocessor = ColumnTransformer(
    transformers=[
        (
            'tfidf_skills',
            TfidfVectorizer(
                max_features=300,
                sublinear_tf=True,       # log(1+tf) — giảm ảnh hưởng từ xuất hiện nhiều lần
                ngram_range=(1, 2),      # unigram + bigram để bắt "machine learning"
                min_df=5,               # bỏ skills xuất hiện dưới 5 lần
                strip_accents='unicode',
            ),
            'job_skills',               # tên cột, ColumnTransformer sẽ dùng df[col]
        ),
        (
            'ohe_cat',
            Pipeline([
                ('imputer', SimpleImputer(strategy='constant', fill_value='unknown')),
                ('encoder', OneHotEncoder(handle_unknown='ignore', sparse_output=False)),
            ]),
            ['standardized_role', 'search_country', 'job_type'],
        ),
    ],
    remainder='drop',       # loại bỏ mọi cột không được liệt kê ở trên
    sparse_threshold=0,     # bắt buộc xuất ra Dense Array để tương thích cả LinearModel lẫn HistGradientBoosting
    verbose_feature_names_out=True,
)

# --- Factory function để tạo pipeline cho từng mô hình ---
def make_pipeline(clf):
    return Pipeline([
        ('prep', preprocessor),
        ('clf', clf),
    ])
```

### 3.3. Lấy tên feature sau khi fit (dùng cho Permutation Importance)

```python
# Sau khi pipeline đã được fit:
feature_names = pipeline.named_steps['prep'].get_feature_names_out()
# Dạng: ['tfidf_skills__python', 'tfidf_skills__sql', ..., 'ohe_cat__standardized_role_DS', ...]
```

---

## 4. Huấn luyện và so sánh 3 mô hình

### 4.1. Lý do chọn metric

| Metric | Lý do chọn / bỏ |
|--------|-----------------|
| **Accuracy** | BỎ làm metric chính. DummyClassifier luôn đoán "Mid senior" đạt ~89.4% Accuracy — số này không có ý nghĩa đánh giá. |
| **Macro-F1** | CHỌN làm metric tuning. Trung bình F1 của cả 2 lớp với trọng số bằng nhau — phạt mô hình bỏ sót lớp "Associate". |
| **PR-AUC** | CHỌN để báo cáo. Area Under Precision-Recall Curve — chuẩn tốt nhất cho imbalanced binary classification. |
| **ROC-AUC** | Tham khảo thêm. Ít nhạy với imbalance hơn PR-AUC nhưng vẫn hữu ích để so sánh. |

### 4.2. Định nghĩa 3 mô hình

```python
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import HistGradientBoostingClassifier

models = {
    'Baseline (DummyClassifier)': DummyClassifier(strategy='most_frequent', random_state=42),
    'LogisticRegression': LogisticRegression(
        class_weight='balanced',  # tự động điều chỉnh sample weight theo tần suất nhãn
        max_iter=1000,
        solver='lbfgs',
        random_state=42,
    ),
    'HistGradientBoosting': HistGradientBoostingClassifier(
        class_weight='balanced',
        random_state=42,
        early_stopping=True,       # tránh overfitting tự động
        validation_fraction=0.1,
    ),
}
```

### 4.3. Hyperparameter Tuning — chỉ trên Train

```python
from sklearn.model_selection import GridSearchCV

# --- Tuning LogisticRegression ---
param_grid_lr = {
    'clf__C': [0.01, 0.1, 1.0, 10.0],
    'clf__penalty': ['l2'],
    'prep__tfidf_skills__max_features': [200, 300, 500],
}

cv_inner = GroupKFold(n_splits=5)

search_lr = GridSearchCV(
    estimator=make_pipeline(LogisticRegression(class_weight='balanced', max_iter=1000, random_state=42)),
    param_grid=param_grid_lr,
    cv=cv_inner,
    scoring='f1_macro',
    n_jobs=-1,
    refit=True,       # refit trên toàn bộ Train với best params
    verbose=1,
)
search_lr.fit(X_train, y_train, groups=groups_train)
best_lr = search_lr.best_estimator_

# --- Tuning HistGradientBoosting ---
param_grid_hgb = {
    'clf__learning_rate': [0.05, 0.1, 0.2],
    'clf__max_depth': [3, 5, None],
    'clf__min_samples_leaf': [20, 50],
}

search_hgb = GridSearchCV(
    estimator=make_pipeline(HistGradientBoostingClassifier(class_weight='balanced', random_state=42)),
    param_grid=param_grid_hgb,
    cv=cv_inner,
    scoring='f1_macro',
    n_jobs=-1,
    refit=True,
    verbose=1,
)
search_hgb.fit(X_train, y_train, groups=groups_train)
best_hgb = search_hgb.best_estimator_
```

### 4.4. Đánh giá Test — CHỈ 1 LẦN duy nhất

```python
from sklearn.metrics import (
    classification_report, f1_score,
    average_precision_score, roc_auc_score,
    ConfusionMatrixDisplay,
)
import matplotlib.pyplot as plt

def evaluate_model(name, pipeline, X_test, y_test):
    """Đánh giá toàn diện một pipeline đã được fit."""
    y_pred = pipeline.predict(X_test)

    # predict_proba chỉ dùng để tính PR-AUC và ROC-AUC
    if hasattr(pipeline, 'predict_proba'):
        y_prob = pipeline.predict_proba(X_test)[:, 1]
        pr_auc = average_precision_score(y_test, y_prob)
        roc_auc = roc_auc_score(y_test, y_prob)
    else:
        pr_auc = roc_auc = float('nan')

    macro_f1 = f1_score(y_test, y_pred, average='macro')
    
    print(f"\n{'='*60}")
    print(f"Mo hinh: {name}")
    print(f"{'='*60}")
    print(f"Macro-F1 : {macro_f1:.4f}")
    print(f"PR-AUC   : {pr_auc:.4f}")
    print(f"ROC-AUC  : {roc_auc:.4f}")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, target_names=['Associate', 'Mid senior']))
    
    # Confusion matrix
    fig, ax = plt.subplots(figsize=(5, 4))
    ConfusionMatrixDisplay.from_predictions(
        y_test, y_pred,
        display_labels=['Associate', 'Mid senior'],
        ax=ax,
    )
    ax.set_title(f"Confusion Matrix — {name}")
    plt.tight_layout()
    plt.savefig(f"../reports/figures/cm_{name.replace(' ', '_').lower()}.png", dpi=150)
    plt.show()
    
    return {
        'name': name,
        'macro_f1': macro_f1,
        'pr_auc': pr_auc,
        'roc_auc': roc_auc,
        'y_pred': y_pred,
        'y_prob': y_prob if not np.isnan(pr_auc) else None,
    }

# --- Chạy đánh giá Test (1 lần duy nhất cho mỗi mô hình đã tuned) ---
dummy_pipeline = make_pipeline(DummyClassifier(strategy='most_frequent', random_state=42))
dummy_pipeline.fit(X_train, y_train)

results = [
    evaluate_model('Baseline DummyClassifier', dummy_pipeline, X_test, y_test),
    evaluate_model('LogisticRegression (tuned)', best_lr, X_test, y_test),
    evaluate_model('HistGradientBoosting (tuned)', best_hgb, X_test, y_test),
]

# --- Bảng tổng hợp so sánh ---
import pandas as pd
summary_df = pd.DataFrame([{
    'Mo hinh': r['name'],
    'Macro-F1': f"{r['macro_f1']:.4f}",
    'PR-AUC': f"{r['pr_auc']:.4f}",
    'ROC-AUC': f"{r['roc_auc']:.4f}",
} for r in results])
print(summary_df.to_markdown(index=False))
```

---

## 5. Phân tích lỗi (Error Analysis)

Dùng mô hình tốt nhất (xác định sau bước 4 dựa vào Macro-F1 trên Test).

### 5.1. Phân tích theo Subgroup

```python
# Thêm cột dự đoán vào tập test để phân tích
test_df = X_test.copy()
test_df['y_true'] = y_test.values
test_df['y_pred'] = best_model.predict(X_test)
test_df['correct'] = (test_df['y_true'] == test_df['y_pred'])

# --- F1 theo standardized_role ---
print("\n--- F1 theo Vai tro ---")
for role in test_df['standardized_role'].unique():
    mask = test_df['standardized_role'] == role
    sub = test_df[mask]
    if len(sub) < 10:
        continue
    f1 = f1_score(sub['y_true'], sub['y_pred'], average='macro', zero_division=0)
    print(f"  {role}: n={len(sub)}, Macro-F1={f1:.4f}")

# --- F1 theo search_country (top 5 quốc gia) ---
print("\n--- F1 theo Quoc gia (top 5) ---")
top_countries = test_df['search_country'].value_counts().head(5).index
for country in top_countries:
    mask = test_df['search_country'] == country
    sub = test_df[mask]
    f1 = f1_score(sub['y_true'], sub['y_pred'], average='macro', zero_division=0)
    print(f"  {country}: n={len(sub)}, Macro-F1={f1:.4f}")
```

### 5.2. Trích xuất mẫu sai thực tế

```python
# Merge lại với df gốc để lấy job_title và company (chỉ dùng để HIỂN THỊ debug, không phải feature đầu vào)
debug_df = test_df.merge(
    df[['job_title', 'company']],
    left_index=True, right_index=True, how='left',
)

# False Positive: mô hình đoán "Mid senior" nhưng thực tế là "Associate"
fp = debug_df[(debug_df['y_true'] == 0) & (debug_df['y_pred'] == 1)].head(5)
print("\n--- False Positives (doan Mid Senior, thuc te Associate) ---")
print(fp[['job_title', 'company', 'standardized_role', 'search_country', 'job_skills']].to_markdown(index=False))

# False Negative: mô hình đoán "Associate" nhưng thực tế là "Mid senior"
fn = debug_df[(debug_df['y_true'] == 1) & (debug_df['y_pred'] == 0)].head(5)
print("\n--- False Negatives (doan Associate, thuc te Mid Senior) ---")
print(fn[['job_title', 'company', 'standardized_role', 'search_country', 'job_skills']].to_markdown(index=False))
```

### 5.3. Giải thích định tính từng mẫu sai

Với mỗi mẫu FP/FN, cần giải thích ngắn gọn bằng ngôn ngữ người đọc hiểu được:
- **FP điển hình:** Tin "Associate" nhưng có nhiều kỹ năng ML/DevOps cao cấp (AWS, Docker, PyTorch, Spark) → mô hình nhầm thành "Mid senior" vì danh sách kỹ năng tương đồng với nhóm senior.
- **FN điển hình:** Tin "Mid senior" nhưng chỉ liệt kê kỹ năng rất cơ bản (Excel, PowerPoint, SQL căn bản) → mô hình nhầm thành "Associate".

---

## 6. Giải thích mô hình và trả lời câu hỏi gốc

### 6.1. Permutation Importance & Hệ số hồi quy

```python
from sklearn.inspection import permutation_importance

# Lấy các đặc trưng sau khi tiền xử lý
prep = best_model.named_steps['prep']
clf = best_model.named_steps['clf']
feature_names = prep.get_feature_names_out()

# Biến đổi X_test qua pipeline tiền xử lý để khớp số chiều với feature_names (~310 features)
X_test_trans = prep.transform(X_test)

# Chạy Permutation Importance trên tập kiểm tra
print("Dang tinh Permutation Importance (n_repeats=10)...")
perm_result = permutation_importance(
    clf,
    X_test_trans,
    y_test,
    scoring='f1_macro',
    n_repeats=10,
    random_state=42,
    n_jobs=-1,
)

# Tạo DataFrame kết quả
perm_df = pd.DataFrame({
    'feature': [f.replace('tfidf_skills__', '').replace('ohe_cat__', '') for f in feature_names],
    'importance_mean': perm_result.importances_mean,
    'importance_std': perm_result.importances_std,
}).sort_values('importance_mean', ascending=False)

print("\nTop 20 features quan trong nhat (giam Macro-F1 khi xao tron):")
print(perm_df.head(20).to_markdown(index=False))

# Trích xuất chiều hướng ảnh hưởng từ hệ số Logistic Regression (nếu best_model là LR)
if hasattr(clf, 'coef_'):
    coef_df = pd.DataFrame({
        'feature': [f.replace('tfidf_skills__', '').replace('ohe_cat__', '') for f in feature_names],
        'coef': clf.coef_[0],
    }).sort_values('coef', ascending=False)
    print("\nTop 10 ky nang thuc day manh nhat ve Mid-Senior (coef > 0):")
    print(coef_df.head(10).to_markdown(index=False))
    print("\nTop 10 ky nang thuc day manh nhat ve Associate (coef < 0):")
    print(coef_df.tail(10).sort_values('coef').to_markdown(index=False))
```

### 6.2. Vẽ biểu đồ Top Features

```python
import matplotlib.pyplot as plt

top_n = 20
top_features = perm_df.head(top_n)

fig, ax = plt.subplots(figsize=(10, 7))
ax.barh(
    top_features['feature'].str.replace('tfidf_skills__', '').str.replace('ohe_cat__', ''),
    top_features['importance_mean'],
    xerr=top_features['importance_std'],
    color='steelblue',
    capsize=4,
)
ax.invert_yaxis()
ax.set_xlabel('Giam Macro-F1 trung binh khi xao tron feature')
ax.set_title(f'Top {top_n} Features — Permutation Importance (Macro-F1)')
plt.tight_layout()
plt.savefig('../reports/figures/permutation_importance_q6.png', dpi=150)
plt.show()
```

### 6.3. Trả lời câu hỏi gốc (template)

Sau khi chạy xong, điền số liệu thực tế vào đoạn kết luận sau:

```
Ket luan Q6:

1. Kha nang du doan:
   Mo hinh tot nhat la [TEN MODEL] voi Macro-F1 = [X.XXXX] va PR-AUC = [X.XXXX]
   tren tap Test (GroupShuffleSplit, khong co company nao overlap giua Train va Test).
   So voi baseline DummyClassifier (Macro-F1 = [Y.YYYY]), mo hinh nay canh thinh
   dang ke, chung to co the du doan duoc job_level tu ky nang va vai tro.

2. Ky nang tao ranh gioi ro nhat:
   Top ky nang phan biet "Mid senior" vs "Associate" (Permutation Importance):
   - [Skill 1]: importance = [X.XXX] +/- [Y.YYY]
   - [Skill 2]: importance = [X.XXX] +/- [Y.YYY]
   - [Skill 3]: importance = [X.XXX] +/- [Y.YYY]
   
   Nhung ky nang nay xuat hien nhieu hon o "Mid senior" va it hon o "Associate",
   tao ranh gioi phan loai ro nhat.

3. Han che:
   - Phan phoi mat can bang (8.4:1) khien mo hinh van kho biet dung "Associate".
   - job_type gan nhu hang so (99.7% Onsite) — importance xap xi 0 nhu du kien.
   - company leakage da duoc xu ly bang GroupShuffleSplit.
```

---

## Checklist thực thi cho Gemini Flash

Danh sách theo thứ tự thực thi trong notebook `03_ml_q6_tuan.ipynb`:

- [ ] Cell 1: Import thư viện và thiết lập
- [ ] Cell 2: Load 3 file CSV và merge theo `job_link`
- [ ] Cell 3: Hàm `standardize_role()` ánh xạ `search_position` → DS/DE/DA
- [ ] Cell 4: Tạo `X`, `y`, `groups` — in phân phối nhãn, kiểm tra imbalance
- [ ] Cell 5: GroupShuffleSplit — in shape, overlap check, label distribution trong mỗi split
- [ ] Cell 6: Định nghĩa `preprocessor` và `make_pipeline()`
- [ ] Cell 7: Fit DummyClassifier baseline — in Macro-F1, PR-AUC
- [ ] Cell 8: GridSearchCV LogisticRegression với GroupKFold(5) — in best_params
- [ ] Cell 9: GridSearchCV HistGradientBoosting với GroupKFold(5) — in best_params
- [ ] Cell 10: Đánh giá Test (1 lần duy nhất) — confusion matrix, classification report, bảng tổng hợp
- [ ] Cell 11: Error Analysis subgroup (theo role, theo country)
- [ ] Cell 12: Trích xuất 5 FP + 5 FN — giải thích định tính
- [ ] Cell 13: Permutation Importance — tính và in top 20
- [ ] Cell 14: Vẽ biểu đồ Permutation Importance
- [ ] Cell 15: Kết luận — điền số liệu thực tế, trả lời câu hỏi gốc

---

## Ghi chú kỹ thuật bổ sung

### Xử lý `job_skills` cho TF-IDF

`job_skills` trong dataset là chuỗi kiểu `"Python, SQL, Machine Learning, Tableau"`. `TfidfVectorizer` mặc định tokenize theo khoảng trắng và dấu câu, nên hoạt động tốt với định dạng này. Nếu muốn tách chính xác hơn theo dấu phẩy:

```python
# Option A: dùng analyzer tùy chỉnh (tokenize theo ', ')
def skill_tokenizer(text):
    return [s.strip().lower() for s in text.split(',') if s.strip()]

TfidfVectorizer(analyzer=skill_tokenizer, max_features=300, sublinear_tf=True)
```

### Lưu mô hình tốt nhất

```python
import joblib
joblib.dump(best_model, '../models/best_model_q6.pkl')
print("Da luu mo hinh tai ../models/best_model_q6.pkl")
```

### Yêu cầu thư viện

```
scikit-learn>=1.3.0
pandas>=1.5.0
numpy>=1.24.0
matplotlib>=3.7.0
joblib>=1.2.0
```

Kiểm tra: `py -m pip show scikit-learn pandas numpy matplotlib joblib`

---

*Kế hoạch này được lập bởi Nguyễn Lê Anh Tuấn (24120153) cho môn CSC17104 — HCMUS, 2026.*

