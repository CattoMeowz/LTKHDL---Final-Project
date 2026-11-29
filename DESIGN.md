# DESIGN.md — Hệ Thống Thiết Kế Slide (Dựa trên `sample_slides.pdf`)

Tài liệu này trích xuất và chuẩn hóa ngôn ngữ thiết kế từ mẫu `sample_slides.pdf` (*Cartoon Blue Cats Minitheme* — Slidesgo) để áp dụng nhất quán cho bộ slide thuyết trình đồ án **CSC17104**.

---

## 1. Bảng Màu Chính Thức (Color Palette)

Theo trang thông số màu của `sample_slides.pdf` (trang 26), toàn bộ slide chỉ sử dụng **4 màu cốt lõi** với độ tương phản cao:

| Vai trò | Tên màu | Mã Hex | Mục đích sử dụng |
|---|---|---|---|
| **Primary Ink** | Charcoal Black | `#191919` | Chữ chính, viền khung (`3.5px`), vòng tròn số thứ tự/icon, nút pill tối, mảng khối hữu cơ (blobs), đường nối |
| **Canvas** | Pure White | `#ffffff` | Nền khung nội dung chính bên trong viền đen, chữ trên nền `#191919` |
| **Primary Accent** | Cartoon Blue | `#7fadf7` | Từ nhấn trong tiêu đề, tiêu đề mục lục/section, dấu bullet (`•`), họa tiết nền Memphis, khối hữu cơ góc, nét nhấn biểu đồ |
| **Secondary Neutral** | Soft Slate Grey | `#ced9e2` | Mảng khối hữu cơ phụ, số liệu phụ lớn, viền/nền thẻ nhẹ, thành phần thứ cấp trong biểu đồ |

> **Quy tắc màu:** Không đưa thêm màu cầu vồng ngoài 4 mã trên vào khung slide (trừ màu sẵn có bên trong ảnh biểu đồ trích xuất từ notebook).

---

## 2. Hệ Thống Chữ Viết (Typography)

Theo trang thông số font của `sample_slides.pdf` (trang 26):
- **Font nguồn mẫu:** `Bowlby One SC` (Display) & `Nunito` (Body/UI).
- **Áp dụng cho tiếng Việt:** Sử dụng **`Nunito`** (từ Google Fonts với đầy đủ dấu tiếng Việt, fallback `"Segoe UI", Arial, sans-serif`) làm họ font thống nhất:
  - **Tiêu đề Cover / Hero:** `46–54px`, weight `800–900`, line-height `1.12`, nhấn 1–2 cụm từ bằng màu `#7fadf7`.
  - **Tiêu đề Slide nội dung:** `32–36px`, weight `800`, căn giữa hoặc căn trái tùy layout, màu `#191919` (hoặc `#7fadf7` cho trang mục lục).
  - **Số liệu nổi bật (Big Number):** `64–88px`, weight `900`, màu `#191919` với dấu phẩy/đơn vị nhấn màu `#7fadf7`.
  - **Nội dung chính / Bullet:** `19–22px`, weight `600`, line-height `1.38`, màu `#191919`.
  - **Nhãn nhỏ / Pill / Footer:** `14–16px`, weight `700`.

---

## 3. Cấu Trúc Khung Nền & Họa Tiết Đặc Trưng (Signature Visuals)

Mỗi slide có tỷ lệ **16:9** (`13.333in × 7.5in`) gồm 3 lớp chồng lên nhau:

1. **Lớp nền họa tiết (Patterned Background):**
   - Nền trắng `#ffffff` phủ họa tiết vẽ tay tối giản (Memphis doodles: vòng tròn nhỏ, tam giác rỗng, nét lượn sóng, cung tròn, dấu chấm) màu `#7fadf7` ở độ mờ nhẹ (`opacity ~0.28`).
2. **Lớp khung nội dung nghiêng nhẹ (Tilted Frame Card):**
   - Khối chữ nhật nền `#ffffff`, viền đen dày `3.5px solid #191919`, cách mép ngoài khoảng `0.42in`, xoay nhẹ `±0.6deg` (lớp nội dung bên trong đặt thẳng `0deg` hoặc cân đối để chữ & biểu đồ hoàn toàn dễ đọc).
3. **Lớp mảng khối & nét vẽ tay góc (Organic Blobs & Doodles):**
   - 2–3 mảng cong hữu cơ (SVG blobs) bo tròn ở các góc đối diện bằng `#191919`, `#7fadf7` và `#ced9e2` đè nhẹ qua viền khung để tạo chiều sâu.
   - Các chi tiết trang trí mảnh: tia sáng nhấn (`\ | /`) màu `#7fadf7` cạnh tiêu đề, dấu chân mèo trắng nhỏ trên mảng `#191919`, hoặc bong bóng thoại đen (`MEOOOW` / từ khóa nhấn) ở trang bìa và trang kết.

---

## 4. Các Mẫu Bố Cục Chuẩn (Layout Archetypes)

Bộ slide sử dụng các archetype trực tiếp từ `sample_slides.pdf`:

1. **Cover Slide (Mẫu trang 1):**
   - Tiêu đề lớn hai màu (`#191919` + `#7fadf7`) bên trái, tai mèo vẽ nét mảnh trên chữ cái đầu, nút pill đen (`#191919`, bo góc `16px`) chứa phụ đề ngắn, và hình minh họa/thông tin nhóm bên phải.
2. **Table of Contents / Grid Số Thứ Tự (Mẫu trang 3):**
   - Tiêu đề `#7fadf7` căn giữa + các mục đánh số `01`, `02`... nằm trong vòng tròn đặc `#191919` (`68px`, chữ trắng), bên cạnh là tên phần + mô tả 1 dòng.
3. **Split List + Visual / Chart (Mẫu trang 6):**
   - Trái (38%): Tiêu đề lớn 2–3 dòng kèm tia nhấn `#7fadf7` + danh sách ngắn 3 ý với chấm tròn `#7fadf7`.
   - Phải (62%): Biểu đồ hoặc ảnh minh họa khung vuông vức sạch sẽ.
4. **2-Column / 3-Column Circle Icon Feature (Mẫu trang 7 & 8):**
   - Tiêu đề lớn căn giữa + 2 hoặc 3 cột cân đối, mỗi cột gồm vòng tròn đen `#191919` chứa icon nét trắng tối giản (`SVG line icon`), tiêu đề đậm và 1–2 dòng ngắn.
5. **Big Number Spotlight (Mẫu trang 18 & 17):**
   - Con số trung tâm cỡ cực đại (`76–88px`, kèm nét tai mèo nhỏ trên số `0` hoặc tia sáng `#7fadf7`) + hộp pill `#191919` nêu thông điệp chính + 2–3 con số phụ bên dưới.
6. **Comparison Table (Mẫu trang 16):**
   - Bảng viền đen `2px solid #191919`, cột đầu tiên nền đen `#191919` chữ trắng `#ffffff`, các ô còn lại nền trắng chữ đen rõ ràng, dùng biểu tượng tròn `#7fadf7` / `#191919` cho trạng thái đạt/không đạt.
7. **Timeline / Process Stages (Mẫu trang 14):**
   - Các mốc xen kẽ trên–dưới nối bằng đường thẳng `#191919` qua các vòng tròn icon đen và thẻ pill thời gian/chỉ số.
8. **Thanks / Q&A Slide (Mẫu trang 20):**
   - Chữ `"Cảm ơn!"` cỡ lớn (`#191919` với dấu `!` màu `#7fadf7`), hình minh họa/bong bóng thoại nhấn bên trái, dãy vòng tròn icon thông tin nhóm và thanh pill đen ghi chú `LLM_USAGE.md` ở dưới cùng.

---

## 5. Nguyên Tắc Trình Bày Nội Dung

- **Ít chữ, tập trung vào nói:** Mỗi slide chỉ hiển thị con số neo, 2–3 ý ngắn (tối đa ~10 chữ/ý) và biểu đồ lớn.
- **Không tràn viền:** Mọi nội dung và biểu đồ nằm gọn trong vùng an toàn của khung trắng có viền đen (`padding >= 0.45in`), tránh bị mảng blob góc che mất chữ.
- **Nhất quán tiếng Việt:** Dùng font `Nunito` hỗ trợ đầy đủ dấu tiếng Việt; giữ lại nguyên bản biểu đồ Matplotlib từ notebook nhưng đặt gọn trên nền trắng sạch.
