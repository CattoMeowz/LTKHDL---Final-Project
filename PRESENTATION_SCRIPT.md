# Kịch Bản Thuyết Trình Tự Nhiên — Đồ Án Cuối Kỳ (CSC17104)

- **Đề tài:** Khảo Sát Nhu Cầu Kỹ Năng & Cơ Hội Việc Làm Ngành Khoa Học Dữ Liệu (LinkedIn 2024)
- **Tổng thời lượng:** **15 phút** trình bày + **10 phút** hỏi đáp (Q&A)
- **Nguyên tắc phối hợp với slide mới:** Slide hiện tại chỉ giữ **từ khóa, con số neo và biểu đồ lớn** để người nghe dễ theo dõi. Người nói **không đọc lại chữ trên slide**, mà kể mạch chuyện tự nhiên: *câu hỏi đặt ra là gì → dữ liệu cho thấy điều gì bất ngờ → vì sao mình tin kết quả đó không bị lệch*.

---

## Phân Bổ Thời Gian & Lượt Nói (15 Phút)

| Lượt | Thành viên | Slide | Nội dung chính | Thời lượng |
|---:|---|---|---|---:|
| 1 | **Võ Hoàng Phúc** (`24120123`) | 1–2 | Chào hỏi, giới thiệu bài toán & thiên lệch nguồn dữ liệu (Mục 3.1) | 1 phút 20 giây |
| 2 | **Nguyễn Đức Duy Tân** (`24120135`) | 3–4 | Kiểm toán chất lượng dữ liệu (Mục 3.2) & bức tranh 6 câu hỏi (Mục 3.3) | 1 phút 40 giây |
| 3 | **Võ Hoàng Phúc** (`24120123`) | 5–7 | **Q1** (Kỹ năng mềm theo vai trò) & **Q2 ML** (Dự đoán vai trò) | 3 phút 40 giây |
| 4 | **Nguyễn Đức Duy Tân** (`24120135`) | 8–9 | **Q3** (Số kỹ năng theo cấp bậc) & **Q4** (5 công nghệ & Python vs R) | 3 phút 05 giây |
| 5 | **Nguyễn Lê Anh Tuấn** (`24120153`) | 10–14 | **Q5** (Bẫy tương quan TTR), **Q6 ML** (Dự đoán cấp bậc), Tổng kết & Q&A | 5 phút 15 giây |

---

## Lời Thoại Tự Nhiên Từng Slide

### Slide 1 — Trang Bìa (0:00 – 0:25 | 25 giây) — **Võ Hoàng Phúc**
- **Trên slide:** Tiêu đề đồ án, tên 3 thành viên và phạm vi phụ trách.
- **Cách nói tự nhiên:**
  > "Dạ em chào thầy/cô và các bạn. Nhóm chúng em gồm ba thành viên: em là Phúc, cùng hai bạn Tân và Tuấn. Hôm nay nhóm xin chia sẻ câu chuyện mà tụi em khai phá được từ hơn **12.200 tin tuyển dụng ngành Khoa học Dữ liệu trên LinkedIn** đầu năm 2024. Thay vì chỉ thống kê bề mặt xem kỹ năng nào hot, nhóm đặt trọng tâm vào việc kiểm chứng xem các con số đó có giữ vững khi xét đến yếu tố công ty, quốc gia hay độ dài mô tả hay không."

---

### Slide 2 — Bối Cảnh & Thiên Lệch Của Bộ Dữ Liệu (0:25 – 1:20 | 55 giây) — **Võ Hoàng Phúc**
- **Trên slide:** 3 thẻ lớn (`12.217 tin`, `84,24% Mỹ`, `89,38% Mid`), 2 thẻ nguồn & phương pháp.
- **Cách nói tự nhiên:**
  > "Dữ liệu gốc của nhóm lấy từ Kaggle theo giấy phép mở ODC-By 1.0, gồm 3 bảng ghép khớp 1–1 trên **12.217 tin** thu thập trong 6 ngày giữa tháng 1/2024. Nhưng trước khi phân tích bất kỳ câu hỏi nào, tụi em nhận ra bộ dữ liệu này lệch rất mạnh ở ba chỗ: hơn 84% tin đến từ truy vấn tại Mỹ, gần như toàn bộ là việc làm trực tiếp (Onsite), và đặc biệt gần **90% là cấp bậc Mid senior** — tức là cứ 10 tin mới có khoảng 1 tin Associate."
  >
  > "Ngoài ra, 12.217 tin này chỉ thuộc về gần 4.000 công ty, có công ty đăng tới hơn 700 tin. Nếu xử lý từng tin độc lập như bình thường thì kết quả rất dễ bị chi phối bởi vài công ty lớn. Đó là lý do xuyên suốt đồ án, tụi em luôn phân tầng và lấy mẫu kiểm chứng theo **cụm công ty**. Tiếp theo, bạn Tân sẽ chia sẻ những gì nhóm phát hiện khi 'mổ xẻ' chất lượng dữ liệu."

---

### Slide 3 — 3 Phát Hiện Trọng Tâm Khi Kiểm Toán Dữ Liệu (1:20 – 2:25 | 65 giây) — **Nguyễn Đức Duy Tân**
- **Trên slide:** 3 thẻ phát hiện bên trái + biểu đồ khám phá 4 ô bên phải.
- **Cách nói tự nhiên:**
  > "Cảm ơn Phúc. Khi kiểm tra kỹ dữ liệu trước lúc chạy mô hình, nhóm gặp ba cái bẫy rất dễ làm sai kết luận nếu bỏ qua:"
  > - *(Chỉ nhẹ vào góc trên bên phải biểu đồ)* "Đầu tiên là câu chuyện nhãn vai trò. Lúc đầu nhóm định dùng cột `search_position` có sẵn, nhưng khi đối chiếu chéo với tiêu đề công việc thật `job_title`, hai cột này **lệch nhau tới gần 44%**. Ví dụ từ khóa tìm kiếm *Agricultural-Research Engineer* lại cào về cả tin *Machine Learning Engineer*. Nên nhóm quyết định suy lại vai trò chuẩn từ chính cụm chức danh trong tiêu đề."
  > - "Thứ hai là tình trạng tin đăng lại hoặc đăng chéo nhiều địa điểm: có tới **hơn 27% tin** bị trùng cặp tiêu đề và công ty, điển hình như biểu đồ top công ty ở dưới cho thấy một tài khoản có thể đăng hàng trăm tin."
  > - "Cuối cùng là nhiễu từ quá trình cào web: hầu hết mô tả đều dính chữ `Show more / Show less` ở cuối và hơn 1.200 tin bị lặp tên kỹ năng. Nhóm đã làm sạch hoàn toàn những nhiễu này trước khi bước vào 6 câu hỏi chính."

---

### Slide 4 — 6 Câu Hỏi Nghiên Cứu & Phân Công Nhóm (2:25 – 3:00 | 35 giây) — **Nguyễn Đức Duy Tân**
- **Trên slide:** 6 thẻ Q1–Q6 (hàng trên: Q1, Q3, Q5; hàng dưới: Q2, Q4, Q6).
- **Cách nói tự nhiên:**
  > "Từ nền dữ liệu sạch đó, nhóm chia đều mỗi bạn hai câu hỏi: Phúc phụ trách kỹ năng mềm ở Q1 và mô hình dự đoán vai trò ở Q2; mình làm về chênh lệch kỹ năng theo cấp bậc ở Q3 và xu hướng 5 công nghệ ở Q4; còn Tuấn lo phần phân tích văn bản mô tả ở Q5, mô hình dự đoán cấp bậc ở Q6 và tổng kết. Toàn bộ các câu đều có kiểm định thống kê hoặc kiểm chứng chống rò rỉ dữ liệu theo công ty. Bây giờ mời Phúc quay lại với hai câu hỏi đầu tiên."

---

### Slide 5 — Q1: Tỷ Trọng Kỹ Năng Mềm Theo Vai Trò (3:00 – 4:30 | 90 giây) — **Võ Hoàng Phúc**
- **Trên slide:** 3 thanh số liệu (DA 5,07%, DS 3,82%, DE 1,83%) + biểu đồ CI 95%.
- **Cách nói tự nhiên:**
  > "Ở câu 1, mình muốn kiểm tra xem giữa ba vai trò chính là Data Analyst, Data Scientist và Data Engineer, vị trí nào cần kỹ năng mềm nhiều hơn. Trên gần 5.000 tin thuộc ba vai trò này, kết quả phân tầng rất rạch ròi: **Data Analyst dẫn đầu với trung bình khoảng 5,1%** kỹ năng mềm — hơn một nửa số tin có nhắc ít nhất một kỹ năng giao tiếp hay làm việc nhóm; tiếp đến là Data Scientist ở mức 3,8%, và Data Engineer thấp nhất chỉ khoảng 1,8%."
  >
  > "Để chắc chắn sự khác biệt này không phải do ngẫu nhiên hay do một vài công ty đăng quá nhiều tin, nhóm chạy bootstrap 2.000 lần theo cụm công ty và hiệu chỉnh p-value theo Holm. Khoảng tin cậy của cả ba vai trò trên biểu đồ tách rời nhau hoàn toàn. Khi thử chia theo quốc gia và cấp bậc, thứ hạng Analyst > Scientist > Engineer vẫn giữ nguyên ở Mỹ, Anh, Canada; chỉ riêng Úc hơi đảo nhẹ nhưng vì mẫu ở Úc chỉ có 121 tin nên dao động lớn. Ngay cả khi bỏ bớt 319 tin nghi đăng lại hay mở rộng từ điển kỹ năng mềm, kết luận này vẫn đứng vững."

---

### Slide 6 — Q2 (ML): Dự Đoán Vai Trò Từ Bộ Kỹ Năng (4:30 – 5:35 | 65 giây) — **Võ Hoàng Phúc**
- **Trên slide:** KPI `Macro-F1: 0,859` + 3 ý chống rò rỉ/nhầm lẫn + Ma trận nhầm lẫn.
- **Cách nói tự nhiên:**
  > "Sang câu 2, mình thử đặt mình vào bài toán của nền tảng tuyển dụng: nếu nhà tuyển dụng chỉ đưa vào một danh sách kỹ năng, hệ thống có đoán đúng được tin đó là Analyst, Engineer hay Scientist không? Để bài kiểm tra công bằng tuyệt đối, mình giấu hoàn toàn tiêu đề và mô tả, lọc bỏ 10 bộ kỹ năng trùng khớp giữa các tin, rồi tách riêng **385 công ty chưa từng xuất hiện** làm tập test."
  >
  > "Kết quả khá ấn tượng: mô hình Linear SVM trên biểu diễn TF-IDF đạt **Macro-F1 là 0,859**, bỏ rất xa mức đoán theo lớp đa số là 0,223. Nhìn vào ma trận nhầm lẫn bên phải, Data Analyst và Data Engineer được nhận diện rất nét, F1 gần 0,90. Còn phần lớn lỗi rơi vào cặp **Data Analyst và Data Scientist** — chiếm tới 48 ca nhầm qua lại, kéo F1 của Data Scientist xuống 0,79."

---

### Slide 7 — Q2 (ML): Kỹ Năng Phân Biệt Rõ Nhất Cho Từng Vai Trò (5:35 – 6:40 | 65 giây) — **Võ Hoàng Phúc**
- **Trên slide:** Biểu đồ 3 cột trọng số Linear SVM + 3 thẻ từ khóa.
- **Cách nói tự nhiên:**
  > "Tại sao mô hình lại phân biệt tốt đến vậy và tại sao lại nhầm hai vai trò kia? Nhìn vào trọng số kỹ năng của mô hình trên biểu đồ: mỗi nghề có một 'chữ ký' rất riêng. Data Analyst gắn liền với trực quan hóa và nghiệp vụ như `data analysis`, `tableau`, `excel`, `power bi`. Data Engineer nổi bật với hạ tầng như `data pipelines`, `data warehousing`, `etl`, `snowflake`. Còn Data Scientist được kéo mạnh bởi `machine learning`, `nlp`, `deep learning` và ngôn ngữ `r`."
  >
  > "Khi mình mở lại 100 tin bị dự đoán sai để đọc, thì phần nhiều là các vị trí lai hoặc cấp quản lý — ví dụ *Data Science Manager* vừa đòi kỹ năng phân tích kinh doanh vừa đòi mô hình hóa. Vì vậy về mặt ứng dụng, mô hình này rất ổn để gợi ý gắn thẻ tự động, còn những tin nằm ở vùng giao thoa Analyst–Scientist chỉ cần gắn cờ cho người kiểm duyệt xem lại. Tiếp theo, mời Tân trình bày Q3 và Q4."

---

### Slide 8 — Q3: Chênh Lệch Số Kỹ Năng Theo Cấp Bậc (6:40 – 8:10 | 90 giây) — **Nguyễn Đức Duy Tân**
- **Trên slide:** KPI `+2,52 mục/tin` (Data Analyst) + 2 ý toàn mẫu/DS/DE + Biểu đồ khoảng tin cậy.
- **Cách nói tự nhiên:**
  > "Cảm ơn Phúc. Ở câu 3, mình kiểm tra một suy nghĩ khá phổ biến của sinh viên khi đi xin việc: tin **Mid senior** có phải lúc nào cũng yêu cầu nhiều kỹ năng hơn **Associate** không? Khi gộp toàn bộ hơn 12.200 tin lại, trung bình Mid senior nhỉnh hơn khoảng 1,27 kỹ năng. Thoạt nghe tưởng đúng, nhưng nhìn dòng đầu tiên trên biểu đồ khoảng tin cậy, thanh sai số bootstrap theo công ty cắt ngang vạch 0, và hiệu ứng Cohen's d chỉ là 0,10 — tức là ở bình diện chung, khác biệt đó không chắc chắn."
  >
  > "Điều thú vị chỉ lộ ra khi tách riêng từng vai trò: **chỉ duy nhất Data Analyst** là có khoảng cách thật sự rõ rệt — bậc Mid senior đòi hỏi nhiều hơn Associate trung bình **2,52 kỹ năng mỗi tin**, khoảng tin cậy hoàn toàn nằm bên dương. Còn với Data Scientist và Data Engineer, ngay từ cấp Associate tin tuyển dụng đã liệt kê sẵn khoảng **27 kỹ năng**, gần như ngang ngửa với Mid senior. Nói cách khác, rào cản gia nhập về độ rộng kỹ thuật ở Engineer và Scientist cao ngay từ đầu."

---

### Slide 9 — Q4: Nhu Cầu 5 Công Nghệ & Ưu Thế Python (8:10 – 9:45 | 95 giây) — **Nguyễn Đức Duy Tân**
- **Trên slide:** 3 thẻ KPI phía trên + 2 biểu đồ cột & khoảng tin cậy bên dưới.
- **Cách nói tự nhiên:**
  > "Sang câu 4, mình khảo sát 5 công nghệ quen thuộc nhất — Python, R, SQL, Power BI, Tableau — giữa các nhóm công ty đăng tin ít hay nhiều, và kiểm tra xem Python có thực sự áp đảo R ở mọi nơi không."
  >
  > *(Chỉ biểu đồ cột bên trái)* "Trên toàn mẫu, **Python chiếm gần 39%** và bám sát là SQL 37%, bỏ xa R ở mức 12,5%. Nhưng tách theo nhóm quy mô đăng tin thì bức tranh khác nhau khá hay: nhóm công ty đăng nhiều (Large) chuộng Python rất mạnh, trên 56%, và ít nhắc Power BI; trong khi nhóm công ty nhỏ (Small) lại cần SQL ngang ngửa Python và đòi hỏi Power BI, Tableau nhiều hơn hẳn."
  >
  > *(Chỉ biểu đồ hiệu Python − R bên phải)* "Còn nếu so trực tiếp Python trừ R, tất cả các điểm đều nằm hoàn toàn bên phải vạch 0: Python thắng R ở **cả 9/9 nhóm vai trò × quy mô** và **12/12 nhóm quốc gia × quy mô**, chênh lệch khủng nhất là ở Data Engineer gần 69 điểm phần trăm. Tuy nhiên có một điểm kiểm tra độ nhạy rất đáng chú ý: khi mình thử loại bỏ các công ty đăng trên 100 tin, khoảng cách Python trừ R ở nhóm Large giảm gần một nửa, từ 42 xuống 22 điểm phần trăm. Điều này nhắc mình rằng vài tài khoản đăng số lượng lớn có thể thổi phồng độ chênh, dù xu hướng Python dẫn đầu vẫn không đổi. Sau đây mời Tuấn tiếp tục với Q5 và Q6."

---

### Slide 10 — Q5: Ảo Giác Tương Quan TTR & Số Kỹ Năng (9:45 – 11:35 | 110 giây) — **Nguyễn Lê Anh Tuấn**
- **Trên slide:** Biểu đồ mật độ + khoảng tin cậy bên trên; 3 thẻ con số bên dưới (`−0,376` → `−0,011` → `+0,003`).
- **Cách nói tự nhiên:**
  > "Cảm ơn Tân. Câu 5 là phần mang lại cho nhóm **phát hiện bất ngờ nhất** khi nối thêm bảng toàn văn mô tả công việc vào phân tích. Ban đầu, như biểu đồ mật độ bên trái, mô tả viết càng dài thì số kỹ năng trích được càng nhiều — tương quan thuận khoảng 0,45, chuyện này dễ hiểu. Nhưng khi nhóm đo **độ đa dạng từ vựng TTR** (tức tỷ lệ từ không lặp trên tổng số từ), tương quan thô giữa TTR và số kỹ năng lại là **âm 0,376** — nhìn vào rất dễ kết luận nhầm rằng tin viết câu chữ đa dạng hơn thì lại yêu cầu ít kỹ năng hơn!"
  >
  > "Nhưng tụi em khựng lại kiểm tra vì về mặt ngôn ngữ học, văn bản càng dài thì từ lặp càng nhiều nên TTR chắc chắn tụt theo độ dài — thực tế tương quan giữa độ dài và TTR lên tới **âm 0,829**. Khi nhóm dùng tương quan hạng riêng phần để khử ảnh hưởng của độ dài, hệ số TTR–kỹ năng **rớt thẳng từ −0,376 về −0,011**, khoảng tin cậy cắt ngang 0."
  >
  > "Để chắc ăn hơn nữa bằng một phép thử trực tiếp, tụi em lấy cùng gần 12.000 tin có ít nhất 100 từ và chỉ đo TTR trên đúng **100 chữ đầu tiên**: kết quả cũng về **+0,003**, gần như bằng 0 tuyệt đối. Hai cách kiểm chứng độc lập chứng minh mối liên hệ âm ban đầu chỉ là một ảo giác thống kê do độ dài mô tả gây ra."

---

### Slide 11 — Q6 (ML): Dự Đoán Cấp Bậc — Mất Cân Bằng & Rủi Ro (11:35 – 12:45 | 70 giây) — **Nguyễn Lê Anh Tuấn**
- **Trên slide:** 3 thẻ KPI (`9,51% Associate`, `Macro-F1: 0,533`, `15,8% / 43,5%`) + 3 ma trận nhầm lẫn.
- **Cách nói tự nhiên:**
  > "Qua câu ML cuối cùng ở Q6, nhóm thử một bài toán khó hơn nhiều: nếu chỉ nhìn danh sách kỹ năng, vai trò chuẩn hóa và quốc gia, mô hình có phân biệt nổi tin **Mid senior** với **Associate** ở các công ty mới không? Ở đây nhóm tuyệt đối không dùng cột tiêu đề thô để tránh lộ chữ 'Senior' hay 'Junior', và chia riêng 790 công ty làm tập test — nơi lớp Associate chỉ có **269 tin, chưa tới 10%**."
  >
  > "Vì lệch lớp nặng như vậy, nhìn vào ma trận bên trái, mô hình Baseline đoán đại toàn bộ là Mid senior vẫn đạt Accuracy tới 90,5% nhưng bỏ sót 100% Associate. Random Forest là mô hình tốt nhất nhóm chọn qua cross-validation, nâng **Macro-F1 lên 0,533** và bắt được **43,5%** tin Associate. Nhưng đánh đổi lại rất đắt: nhìn ô góc trên bên phải của Random Forest, nó báo nhầm tới 622 tin Mid senior thành Associate, khiến **Precision chỉ đạt 15,8%** — tức đoán 6 ca mới trúng khoảng 1 ca."

---

### Slide 12 — Q6 (ML): Tín Hiệu Kỹ Năng & Khuyến Nghị (12:45 – 13:45 | 60 giây) — **Nguyễn Lê Anh Tuấn**
- **Trên slide:** Biểu đồ Permutation Importance + 2 thẻ bên dưới.
- **Cách nói tự nhiên:**
  > "Để hiểu tại sao mô hình yếu như vậy, nhóm chạy **Permutation Importance**. Biểu đồ bên trái cho thấy tín hiệu chủ yếu đến từ danh sách kỹ năng, còn quốc gia gần như vô nghĩa. Soi kỹ vào từng kỹ năng bên phải, mô hình dựa nhiều vào những mục như `data entry` hay `attention to detail` để đoán Associate."
  >
  > "Và chính điều đó tạo ra bẫy lỗi: những tin mang chức danh *Senior Data Entry Operator* vẫn có kỹ năng `data entry` nên bị đoán nhầm thành Associate; ngược lại nhiều tin có chữ *Senior* lại được nguồn gốc gắn nhãn Associate. Bởi vậy kết luận thực tế của Q6 là **không được dùng mô hình này để tự động gắn nhãn cấp bậc**, mà chỉ dùng điểm xác suất để lọc ra những tin có dấu hiệu gắn nhãn mâu thuẫn cho người kiểm duyệt rà lại."

---

### Slide 13 — 5 Thông Điệp Chính Từ Bộ Dữ Liệu (13:45 – 14:25 | 40 giây) — **Nguyễn Lê Anh Tuấn**
- **Trên slide:** 5 dòng tóm tắt `01`–`05`.
- **Cách nói tự nhiên:**
  > "Khép lại toàn bộ 6 câu hỏi, nhóm đúc kết 5 thông điệp ngắn gọn nhất: Thứ nhất, ở Q5, tương quan âm giữa độ đa dạng từ vựng và số kỹ năng chỉ là ảo giác do độ dài mô tả. Thứ hai, Data Analyst cần tỷ trọng kỹ năng mềm cao nhất, gấp gần 3 lần Data Engineer. Thứ ba, sự nhảy vọt số lượng kỹ năng từ Associate lên Mid senior chỉ rõ nét ở Data Analyst. Thứ tư, Python áp đảo R trên mọi vai trò và quốc gia nhưng độ chênh bị khuếch đại bởi vài đơn vị đăng rất nhiều tin. Và cuối cùng, bộ kỹ năng giúp phân biệt vai trò cực tốt, nhưng chưa đủ để định vị cấp bậc công việc."

---

### Slide 14 — Giới Hạn, Hướng Phát Triển & Kết Thúc (14:25 – 15:00 | 35 giây) — **Nguyễn Lê Anh Tuấn**
- **Trên slide:** 3 thẻ hướng phát triển + khung cảm ơn & `LLM_USAGE.md`.
- **Cách nói tự nhiên:**
  > "Về giới hạn, kết quả nhóm rút ra gắn với ảnh chụp LinkedIn 6 ngày đầu năm 2024 và hơn 84% từ thị trường Mỹ, cũng như phụ thuộc vào bộ trích xuất kỹ năng sẵn có của nguồn. Nếu có thêm thời gian, nhóm muốn kiểm toán sâu hơn các tin bị nhầm nhãn ở Q2 và Q6, thu thập thêm dữ liệu ở nhiều thời điểm khác nhau để kiểm tra tính ổn định, và đo TTR theo nhiều cửa sổ cố định dọc theo bài đăng."
  >
  > "Toàn bộ code, môi trường chạy lại và nhật ký sử dụng công cụ AI đều được nhóm ghi minh bạch trong repo. Nhóm em xin cảm ơn thầy/cô đã lắng nghe và rất mong nhận được câu hỏi phản biện ạ."

---

## Chuẩn Bị Phản Biện Q&A (10 Phút — Cả 3 Thành Viên)

> **Lưu ý từ đề bài:** Giảng viên có thể hỏi **bất kỳ thành viên nào** về **bất kỳ phần nào** của đồ án (kể cả phần của bạn khác). Cả nhóm nắm chắc 8 ý cốt lõi sau:

1. **Tại sao phải chia theo `company` (`GroupShuffleSplit`) ở Q2, Q6 và Bootstrap theo cụm công ty ở Q1, Q3, Q4, Q5?**
   - *Ý trả lời:* Tin cùng một công ty thường dùng chung template hoặc đăng lặp (top 1 công ty có tới 732 tin). Chia ngẫu nhiên sẽ làm tin của cùng công ty lọt vào cả train và test (**company leakage**), cho điểm số ảo cao. Tương tự, bootstrap từng dòng riêng lẻ sẽ thu hẹp sai khoảng tin cậy CI 95% vì các tin cùng công ty không độc lập.

2. **Tại sao bỏ `search_position` và suy `standardized_role` từ `job_title`?**
   - *Ý trả lời:* Hai cột bất đồng **43,84%**. `search_position` chỉ là từ khóa dùng để cào dữ liệu (ví dụ *Agricultural-Research Engineer* 943 tin nhưng tiêu đề thật là *Senior Machine Learning Engineer*).

3. **Tại sao Q2 và Q6 dùng `Macro-F1` thay cho `Accuracy`?**
   - *Ý trả lời:* Lớp bị lệch mạnh, đặc biệt Q6 lớp `Associate` chỉ chiếm **9,51%** tập test. Nếu đoán toàn bộ là `Mid senior`, Accuracy vẫn đạt **90,49%** nhưng Recall lớp Associate bằng 0. `Macro-F1` đánh giá công bằng mọi lớp.

4. **Tại sao Q2 phải khử 10 bộ kỹ năng trùng khớp hoàn toàn trước khi chia train/test?**
   - *Ý trả lời:* Tránh việc hai công ty khác nhau đăng cùng một chuỗi kỹ năng y hệt rơi vào cả train và test, đảm bảo mô hình không "học tủ" chuỗi đầu vào.

5. **Giải thích cơ chế vì sao TTR tương quan âm (−0,376) rồi lại về −0,011 khi xét độ dài?**
   - *Ý trả lời:* Theo Heap's Law, số từ phân biệt tăng chậm hơn tổng số từ nên TTR giảm mạnh khi văn bản dài lên ($r_s = -0,829$). Trong khi văn bản dài lại trích được nhiều kỹ năng hơn (+0,447). Độ dài là biến gây nhiễu tạo ra tương quan âm giả; giữ cố định độ dài (partial Spearman hoặc cắt đúng 100 token đầu) làm tương quan biến mất (−0,011 và +0,003).

6. **Tại sao Q6 không đưa `job_title` thô hay `job_summary` vào mô hình dự đoán cấp bậc?**
   - *Ý trả lời:* Dùng `job_title` thô có từ khóa `"Senior"` / `"Junior"` sẽ làm mô hình học luật tầm thường gắn với cách nguồn tạo nhãn (rò rỉ nhãn). Mục tiêu Q6 là kiểm tra xem **riêng bộ kỹ năng, vai trò chuẩn hóa và quốc gia** có phân tách được cấp bậc không.

7. **Tại sao ở Q4 khi bỏ các công ty đăng >100 tin thì chênh lệch Python − R ở nhóm Large giảm từ 42,4 xuống 22,4 đpt?**
   - *Ý trả lời:* Nhóm Large (≥50 tin) chỉ gồm 12 công ty nhưng chiếm 2.224 tin, bị chi phối nặng bởi vài tài khoản đăng hàng trăm tin có tỷ lệ Python cao và R rất thấp (như *Jobs for Humanity* 732 tin). Bỏ nhóm >100 tin giúp thấy tác động của trọng số các tài khoản lớn này.

8. **Đã xử lý kỹ năng trùng trong 1 tin và dòng `"Show more/Show less"` như thế nào?**
   - *Ý trả lời:* Chuẩn hóa chữ thường/khoảng trắng và đếm mỗi kỹ năng **tối đa 1 lần/tin** (xử lý 1.298 tin có mục lặp); xóa chuỗi giao diện `"Show more / Show less"` ở cuối **12.206 mô tả** bằng regex trước khi đếm từ và tính TTR.
