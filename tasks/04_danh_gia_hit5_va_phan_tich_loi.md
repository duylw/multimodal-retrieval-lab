# Task 04: Đánh giá Hit@5, lập bảng so sánh & phân tích lỗi

**Người phụ trách gợi ý:** Cả 2 thành viên (Thành viên 2 viết script chạy, cả 2 cùng phân tích kết quả).

---

## 1. What (Làm gì?)
- Viết script `src/evaluate.py` chạy cả Phương pháp 1 (BM25) và Phương pháp 2 (SigLIP 2) trên toàn bộ 10 câu truy vấn trong `data/queries.csv`.
- Tính chỉ số **Hit@5** bắt buộc (có thể kèm **MRR@5** hoặc **Precision@5** để làm rõ thứ hạng), xuất bảng kết quả chi tiết ra `results/comparison_table.md`.
- Phân tích và chọn ra **1 trường hợp làm tốt** và **1–2 trường hợp xử lý chưa tốt** để phục vụ báo cáo.

---

## 2. Why (Tại sao?)
- **Yêu cầu cốt lõi của bài nộp:** Đề bài bắt buộc nộp bảng 10 truy vấn, ID ảnh phù hợp, Top-5 kết quả của hai phương pháp, báo cáo `Hit@5` (trên 10 truy vấn) và nhận xét ngắn về ít nhất một trường hợp hệ thống xử lý chưa tốt.
- **Hiểu sâu nguyên nhân kỹ thuật:** Việc xem kỹ Top-5 và thứ hạng (không chỉ nhìn mỗi Hit@5) giúp giải thích rõ *tại sao* một ảnh đúng lại đứng #1 hoặc bị đẩy xuống #5 hay rớt khỏi Top-5 khi demo trước giảng viên.

---

## 3. How (Làm như thế nào?)
1. **Viết script đánh giá (`src/evaluate.py`):**
   - Đọc từng dòng trong `data/queries.csv` (`query_id, query_text, ground_truth_ids`).
   - Gọi `search_bm25` và `search_siglip2` để lấy Top-5 ID ảnh + điểm số.
   - Tính `Hit@5`: trả về `1` nếu tập Top-5 có ít nhất 1 ID nằm trong `ground_truth_ids`, ngược lại `0`; tổng hợp `Hit@5 = số câu Hit / 10`.
   - Tính thêm `MRR@5` (nghịch đảo thứ hạng của ảnh đúng đầu tiên) để so sánh chất lượng xếp hạng khi cả 2 cùng đạt Hit.
2. **Xuất bảng kết quả (`results/comparison_table.md`):**
   - Tạo bảng gồm các cột: `ID | Truy vấn | Ground Truth | Top-5 BM25 (Hit?) | Top-5 SigLIP 2 (Hit?) | Nhận xét ngắn`.
   - Lưu lại Top-5 đầy đủ (có thể lưu thêm file JSON/CSV chi tiết để tiện tra cứu).
3. **Phân tích lỗi & chọn case demo:**
   - **Chọn 1 case tốt:** VD truy vấn ngữ nghĩa mà SigLIP 2 thắng rõ BM25 (nhờ hiểu bối cảnh/màu sắc mà caption ghi thiếu từ khóa) hoặc cả 2 cùng tốt.
   - **Chọn 1–2 case hạn chế:** Kiểm tra nguyên nhân thực tế từ kết quả chạy (VD: câu phủ định *"món ăn không có thịt"* khiến cả BM25 và SigLIP 2 vẫn kéo ảnh có thịt lên đầu vì dính từ khóa `"thịt"`; hoặc BM25 mất điểm do sai khác từ đồng nghĩa; hoặc SigLIP 2 nhầm lẫn món Việt đặc thù). Viết đoạn nhận xét súc tích ngay dưới bảng.

---

## 4. Kết quả bàn giao (Deliverable)
- Script `src/evaluate.py` chạy tái lập được toàn bộ số liệu.
- File `results/comparison_table.md` hoàn chỉnh bảng 10 truy vấn, điểm `Hit@5` và phần phân tích trường hợp làm chưa tốt.
