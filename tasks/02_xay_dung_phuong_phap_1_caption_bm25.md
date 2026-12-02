# Task 02: Xây dựng Phương pháp 1 — Captioning + Tìm kiếm từ khóa (BM25)

**Người phụ trách gợi ý:** Thành viên 1.

---

## 1. What (Làm gì?)
- Sinh mô tả văn bản (caption) offline cho toàn bộ 50 ảnh theo đúng ngôn ngữ đã chốt ở Task 01, lưu vào `data/captions.csv`.
- Xây dựng module tìm kiếm văn bản sử dụng thuật toán **BM25** (`src/bm25_search.py`) để nhận vào 1 câu query bất kỳ và trả về Top-5 ảnh có điểm cao nhất.

---

## 2. Why (Tại sao?)
- **Đúng bản chất tìm kiếm theo từ khóa (Lexical Search):** Đóng vai trò là phương pháp đối chứng truyền thống (biến ảnh thành văn bản rồi so khớp từ vựng) để so sánh trực tiếp với tìm kiếm ngữ nghĩa đa phương thức ở Phương pháp 2.
- **Chọn BM25 thay vì TF-IDF thuần:** BM25 có cơ chế bão hòa tần suất từ (tránh lặp từ khóa gây lệch điểm) và chuẩn hóa theo độ dài mô tả, chuẩn thực tế hơn trong bài toán Information Retrieval.
- **Sinh caption trước & dùng prompt trung lập:** Lưu sẵn `captions.csv` giúp lúc demo 5 phút trả kết quả tức thì (< 0.1 giây), đồng thời giữ công bằng vì caption không được viết "mớm sẵn" từ khóa từ 10 câu query.

---

## 3. How (Làm như thế nào?)
1. **Sinh caption cho 50 ảnh:**
   - Dùng 1 prompt cố định cho cả 50 ảnh.
     - *Nếu dùng Tiếng Việt:* Dùng VLM mạnh về tiếng Việt (Gemini Vision / Qwen2.5-VL) với prompt: *"Mô tả ngắn gọn trong 1–2 câu bằng tiếng Việt những gì nhìn thấy trong ảnh món ăn/đồ uống này: loại món, nguyên liệu chính, màu sắc, cách trình bày."*
     - *Nếu dùng Tiếng Anh:* Dùng BLIP-2 / Florence-2 hoặc VLM tương ứng với prompt tiếng Anh tương đương.
   - Lưu kết quả vào `data/captions.csv` (`image_id, caption`). Kiểm tra nhanh để đảm bảo không ảnh nào bị lỗi rỗng hoặc sai ngôn ngữ.
2. **Tiền xử lý văn bản (Preprocessing):**
   - Viết hàm chuẩn hóa chung áp dụng cho cả `caption` và `query`: chuyển về chữ thường (`lowercase`), bỏ dấu câu.
   - *Nếu là Tiếng Việt:* Tách từ bằng `underthesea` hoặc `pyvi` (ví dụ ghép `"bánh_mì"`, `"màu_xanh"`) hoặc kết hợp unigram + bigram để tránh khớp nhầm các từ đơn rời rạc.
3. **Cài đặt BM25 (`src/bm25_search.py`):**
   - Dùng thư viện `rank_bm25` (`BM25Okapi`) lập chỉ mục trên tập 50 caption đã tách từ.
   - Cung cấp hàm `search_bm25(query, top_k=5)` trả về danh sách `(image_id, score, caption)` để vừa dùng cho đánh giá vừa hiển thị khi demo.

---

## 4. Kết quả bàn giao (Deliverable)
- File `data/captions.csv` chứa đủ mô tả cho 50 ảnh.
- Module `src/bm25_search.py` chạy độc lập, trả về Top-5 dưới 0.1 giây cho bất kỳ câu query mới nào.
