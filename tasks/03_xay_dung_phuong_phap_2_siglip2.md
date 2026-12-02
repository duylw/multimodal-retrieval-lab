# Task 03: Xây dựng Phương pháp 2 — Tìm kiếm ngữ nghĩa với SigLIP 2

**Người phụ trách gợi ý:** Thành viên 2.

---

## 1. What (Làm gì?)
- Dùng mô hình Vision-Language **SigLIP 2** (`google/siglip2-base-patch16-256`) để trích xuất và lưu sẵn vector đặc trưng (embeddings) của 50 ảnh vào `embeddings/siglip2_imgs.npy`.
- Xây dựng module tìm kiếm ngữ nghĩa (`src/siglip2_search.py`) mã hóa câu query đầu vào, tính **Cosine Similarity** với 50 vector ảnh và trả về Top-5 ảnh phù hợp nhất.

---

## 2. Why (Tại sao?)
- **Vượt qua giới hạn khớp từ khóa cứng nhắc:** SigLIP 2 ánh xạ cả ảnh và văn bản vào cùng một không gian vector ngữ nghĩa, nhờ đó hiểu được các mô tả trực quan (màu sắc, kết cấu, cảm giác) hoặc từ đồng nghĩa ngay cả khi không trùng từ vựng với caption.
- **Tối ưu tốc độ cho demo live 5 phút:** Việc tính trước (`pre-compute`) embedding cho 50 ảnh giúp hệ thống chỉ cần encode 1 câu query mỗi lần người dùng tìm kiếm, phản hồi nhanh ngay cả trên CPU/Colab mà không phải xử lý lại 50 ảnh.

---

## 3. How (Làm như thế nào?)
1. **Cài đặt và load model:**
   - Dùng `transformers` (`AutoModel`, `AutoProcessor`) tải `google/siglip2-base-patch16-256` (nhẹ, đa ngôn ngữ, chạy tốt trên Colab T4 hoặc CPU).
2. **Pre-compute embedding cho 50 ảnh:**
   - Đọc lần lượt 50 ảnh theo đúng thứ tự `image_id` trong `metadata.csv`.
   - Đưa qua `processor` và `model.get_image_features(...)`.
   - **Chuẩn hóa L2** (`emb = emb / emb.norm(dim=-1, keepdim=True)`) rồi lưu ma trận `(50, D)` thành file `embeddings/siglip2_imgs.npy` kèm danh sách `image_id` tương ứng.
3. **Xây dựng hàm tìm kiếm (`src/siglip2_search.py`):**
   - Khi nhận `query`: đưa về chữ thường (`query.lower()`).
   - Gọi `processor(text=[query], padding="max_length", max_length=64, truncation=True, return_tensors="pt")` (tuân thủ đúng chuẩn padding của SigLIP 2).
   - Trích xuất text embedding qua `model.get_text_features(...)` và **chuẩn hóa L2**.
   - Tính tích vô hướng (`text_emb @ img_embs.T`) để ra Cosine Similarity, sắp xếp giảm dần và trả về Top-5 `(image_id, score)`.

---

## 4. Kết quả bàn giao (Deliverable)
- File `embeddings/siglip2_imgs.npy` (embedding của 50 ảnh).
- Module `src/siglip2_search.py` chạy mượt với hàm `search_siglip2(query, top_k=5)`.
