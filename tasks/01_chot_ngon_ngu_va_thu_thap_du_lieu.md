# Task 01: Chốt ngôn ngữ, thu thập 50 ảnh & thiết kế 10 truy vấn

**Người phụ trách gợi ý:** Cả 2 thành viên phối hợp (Thành viên 1 làm chính phần thu thập ảnh & nguồn).

---

## 1. What (Làm gì?)
- Kiểm tra nhanh hiệu năng tiếng Việt vs tiếng Anh của SigLIP 2 trên một tập nhỏ (~10 ảnh, 3 câu query) để chốt **1 ngôn ngữ thống nhất** cho toàn bộ hệ thống.
- Thu thập **50 ảnh** món ăn/đồ uống chia làm 3 nhóm (Món ăn Việt Nam, Đồ uống, Thức ăn nhanh) và lưu đầy đủ thông tin nguồn ảnh vào `data/metadata.csv`.
- Thiết kế **10 truy vấn** có độ phân hóa và gán nhãn danh sách ID ảnh đúng (**Ground Truth**) vào `data/queries.csv` trước khi chạy đánh giá chính thức.

---

## 2. Why (Tại sao?)
- **Tránh lệch ngôn ngữ gây hỏng phép so sánh:** BM25 khớp từ khóa sẽ thất bại hoàn toàn nếu caption và query khác ngôn ngữ; đồng thời cần xác nhận SigLIP 2 xử lý tiếng Việt đủ ổn trước khi dùng tiếng Việt cho toàn bài (hoặc chuyển sang tiếng Anh nếu cần).
- **Đáp ứng yêu cầu bắt buộc của đề bài:** Nộp đủ 50 ảnh kèm nguồn gốc rõ ràng và gán nhãn Ground Truth **trước** khi chạy so sánh để đảm bảo tính khách quan.
- **Tránh bộ test quá dễ:** Nếu 50 ảnh quá tách biệt, cả 2 phương pháp dễ cùng đạt `Hit@5 = 10/10`, không thấy được sự khác biệt giữa tìm theo từ khóa và tìm theo ngữ nghĩa.

---

## 3. How (Làm như thế nào?)
1. **Bước test chốt ngôn ngữ (15 phút):**
   - Lấy ~10 ảnh mẫu và 3 câu query tiếng Việt (`"món nước có nhiều rau"`, `"món ăn có bánh mì và thịt"`, `"đồ uống có màu xanh"`).
   - Chạy thử `google/siglip2-base-patch16-256` trên Colab. Nếu xếp hạng ổn → **chốt Tiếng Việt** toàn bộ; nếu quá kém → **chốt Tiếng Anh** (hoặc query Việt + dịch Anh cho cả 2 phương pháp).
2. **Thu thập 50 ảnh (`images/001.jpg` ... `050.jpg`):**
   - Tải từ Unsplash / Pexels / Pixabay hoặc ảnh tự chụp (~20 món Việt, ~15 đồ uống, ~15 thức ăn nhanh).
   - Cố ý chọn các ảnh có **độ nhiễu tự nhiên** (nhiều loại món nước khác nhau, nhiều đồ uống màu xanh khác nhau, nhiều loại bánh mì/burger).
   - Ghi ngay vào `data/metadata.csv` các cột: `image_id, filename, category, dish_name, source_url`.
3. **Thiết kế 10 truy vấn (`data/queries.csv`):**
   - **3 câu khớp từ khóa trực diện:** VD *"đồ uống có màu xanh"*, *"món ăn có bánh mì và thịt"*, *"một tô mì hoặc phở nóng"*.
   - **4 câu ngữ nghĩa / gián tiếp:** VD *"món nước thanh đạm có nhiều rau"*, *"đồ ăn nhanh chiên giòn"*, *"đồ uống mát lạnh giải nhiệt"*, *"bữa sáng có cà phê"*.
   - **3 câu khó / bẫy ngữ nghĩa:** VD *"món ăn không có thịt"* (bẫy phủ định), *"món cuốn chấm nước mắm"*, *"trà sữa có trân châu đen"*.
4. **Gán nhãn Ground Truth:**
   - Cả 2 thành viên cùng xem qua 50 ảnh và điền cột `ground_truth_ids` (khoảng 2–5 ID/truy vấn) vào `data/queries.csv` rồi khóa file lại trước khi chạy code đánh giá.

---

## 4. Kết quả bàn giao (Deliverable)
- Thư mục `images/` đủ 50 ảnh đánh số `001`–`050`.
- File `data/metadata.csv` và `data/queries.csv` đã chốt xong.
