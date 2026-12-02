# Task 05: Giao diện demo live, tài liệu README & đóng gói nộp bài

**Người phụ trách gợi ý:** Cả 2 thành viên cùng hoàn thiện và tập dượt.

---

## 1. What (Làm gì?)
- Xây dựng giao diện demo trực quan (`app.py` bằng Streamlit/Gradio hoặc `demo.ipynb`) hiển thị song song Top-5 ảnh của cả BM25 và SigLIP 2 khi nhập câu truy vấn mới.
- Viết `README.md` chuẩn chỉnh theo yêu cầu đề bài và chuẩn bị kịch bản thuyết trình **5 phút**.
- Kiểm tra toàn bộ cấu trúc thư mục và nén thành tệp **ZIP** để nộp.

---

## 2. Why (Tại sao?)
- **Phục vụ trực tiếp phần Demo 5 phút:** Yêu cầu kiểm tra trực tiếp đòi hỏi chạy 2 truy vấn đã chuẩn bị (1 tốt, 1 hạn chế) và thử ngay **1 truy vấn được thay đổi tại chỗ** rồi giải thích thứ hạng kết quả. Giao diện hiển thị song song 2 cột Top-5 (kèm điểm số và caption) giúp giảng viên nhìn là hiểu ngay trong vài giây.
- **Đảm bảo đủ điều kiện chấm bài:** Tránh mất điểm vì thiếu README, thiếu file nguồn ảnh hoặc code không chạy được trên máy khác.

---

## 3. How (Làm như thế nào?)
1. **Dựng giao diện demo (`app.py` hoặc `demo.ipynb`):**
   - Load sẵn `data/captions.csv` và `embeddings/siglip2_imgs.npy` khi khởi động (chỉ load model text encoder SigLIP 2 1 lần).
   - Có ô nhập query (hoặc chọn nhanh từ 10 query có sẵn) + nút tìm kiếm.
   - Hiển thị 2 cột song song:
     - **Cột trái (BM25 + Caption):** Top-5 ảnh, rank #1–#5, điểm BM25 và câu caption đi kèm (để dễ chỉ ra vì sao khớp/trượt từ khóa).
     - **Cột phải (SigLIP 2):** Top-5 ảnh, rank #1–#5 và điểm Cosine Similarity.
2. **Viết `README.md`:**
   - Ghi rõ: Tên đề tài, thông tin 2 thành viên (tên, MSSV), mô tả ngắn 2 phương pháp, cấu trúc thư mục, hướng dẫn cài đặt thư viện (`requirements.txt`) và lệnh chạy đánh giá + demo.
3. **Chuẩn bị kịch bản demo 5 phút (chia đều 2 người):**
   - *Phút 0–1:* Giới thiệu bài toán, bộ 50 ảnh món ăn, cách gán nhãn trước khi chạy và kiến trúc 2 phương pháp.
   - *Phút 1–2.5:* Trình bày bảng `Hit@5` và chạy **1 query làm tốt** (giải thích lựa chọn kỹ thuật của 2 phương pháp).
   - *Phút 2.5–4:* Chạy **1 query còn hạn chế** (giải thích nguyên nhân sai lệch thứ hạng).
   - *Phút 4–5:* Nhập **1 query thay đổi tại chỗ** do giảng viên đề xuất và giải thích tại sao Top-5 lại xếp như vậy.
   - *Lưu ý:* Đảm bảo mỗi thành viên đều trực tiếp giải thích được ít nhất 1 lựa chọn kỹ thuật hoặc 1 kết quả thực tế.
4. **Kiểm tra & nén ZIP:**
   - Rà soát checklist từ `description.txt`: Mã nguồn/notebook + `README.md`, 50 ảnh + `metadata.csv`, `comparison_table.md` (10 query, ground truth, kết quả 2 phương pháp, nhận xét case lỗi). Nén toàn bộ thư mục dự án thành 1 file `.zip`.

---

## 4. Kết quả bàn giao (Deliverable)
- Giao diện demo chạy ổn định, phản hồi tức thì khi đổi query tại chỗ.
- File `README.md`, `requirements.txt` và tệp `.zip` sẵn sàng nộp.
