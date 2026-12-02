# Đánh Giá & Gợi Ý Thực Hiện Bài Toán: Tìm Kiếm Món Ăn Theo Mô Tả

> Dựa trên yêu cầu trong `description.txt` (nhóm 2 người, 50 ảnh, 10 truy vấn, so sánh 2 phương pháp bằng **Hit@5**, demo trực tiếp 5 phút).

---

## 1. Đánh giá chung về đề xuất hiện tại

### Điểm mạnh
- **Đề tài thực tế & trực quan**: Tìm món ăn khi chỉ nhớ hình dáng/thành phần (không nhớ tên món) là nhu cầu quen thuộc trên app giao đồ ăn/review ẩm thực. Rất dễ đánh giá bằng mắt và dễ tạo ấn tượng khi demo 5 phút.
- **Cặp phương pháp đối lập rõ ràng**:
  - **Phương pháp 1 (Captioning + BM25/TF-IDF)**: Hướng *2 giai đoạn (Ảnh → Văn bản → Tìm kiếm từ khóa)*.
  - **Phương pháp 2 (SigLIP 2)**: Hướng *Tìm kiếm ngữ nghĩa đa phương thức trực tiếp (Ảnh & Văn bản trong cùng không gian vector)*.
  - Cặp này rất sát tinh thần môn Truy vấn thông tin đa phương tiện (CS336), dễ giải thích sự khác biệt về mặt kỹ thuật.

### Những điểm cần lưu ý / rủi ro cần xử lý sớm
1. **Lệch ngôn ngữ ở Phương pháp 1 (Rất quan trọng)**:
   - Truy vấn của nhóm là **tiếng Việt** (`"món nước có nhiều rau"`, `"đồ uống có màu xanh"`).
   - Các model captioning phổ biến (BLIP, Florence-2...) mặc định sinh caption **tiếng Anh**. Nếu đem so khớp BM25/TF-IDF trực tiếp với truy vấn tiếng Việt sẽ **không khớp được từ nào**.
2. **Nguy cơ bộ ảnh quá "dễ"**:
   - Nếu 50 ảnh quá tách biệt nhau, cả 2 phương pháp đều dễ đạt `Hit@5 = 10/10`, lúc đó sẽ khó so sánh và thiếu điểm nhấn khi phân tích hạn chế.
3. **Khả năng hiểu tiếng Việt & món ăn Việt của SigLIP 2**:
   - SigLIP 2 hỗ trợ đa ngôn ngữ tốt hơn CLIP cũ, nhưng các khái niệm đặc thù Việt Nam (ví dụ: *bún riêu, hủ tiếu, món nước*) vẫn có thể yếu hơn mô tả trực quan (màu sắc, hình dạng, nguyên liệu). Tuy nhiên, đây lại có thể là **điểm phân tích hay** trong phần hạn chế.
4. **Yêu cầu demo live query trong 5 phút**:
   - Khi giảng viên thay đổi truy vấn tại chỗ, hệ thống phải trả kết quả ngay lập tức (không được chạy lại captioning hay encode lại 50 ảnh lúc demo).

---

## 2. Những thay đổi & tinh chỉnh nên áp dụng

### A. Về dữ liệu (50 ảnh & 10 truy vấn)
- **Cơ cấu 50 ảnh có độ nhiễu hợp lý**: Chia thành ~3 nhóm chính (Món Việt ~20 ảnh, Đồ uống ~15 ảnh, Thức ăn nhanh ~15 ảnh), trong mỗi nhóm có nhiều ảnh **gần giống nhau** (ví dụ: nhiều món nước khác nhau như phở, bún bò, hủ tiếu, mì cay; nhiều đồ uống xanh như matcha, sinh tố bơ, trà xanh; nhiều loại bánh mì/burger/sandwich).
- **Ghi nguồn ảnh ngay từ đầu**: Tạo file `metadata.csv` lưu `image_id, filename, source_url, author_or_license, category` để nộp kèm tệp ZIP đúng yêu cầu đề bài. Ưu tiên nguồn miễn phí rõ bản quyền như Unsplash, Pexels, Pixabay hoặc ảnh tự chụp.
- **Gán nhãn Ground Truth TRƯỚC khi chạy model**: Với mỗi truy vấn trong 10 truy vấn, tự thống nhất và ghi lại danh sách ID ảnh đúng trước khi chạy code. Mỗi truy vấn nên có khoảng **2–5 ảnh đúng** trong tập 50 ảnh để chỉ số `Hit@5` phản ánh đúng năng lực hệ thống.

### B. Về Phương pháp 1: Captioning + BM25 (khuyên dùng BM25 thay vì TF-IDF)
- **Chọn BM25 (`rank_bm25`)**: Chuẩn hơn TF-IDF trong bài toán truy vấn văn bản vì có chuẩn hóa độ dài câu và bão hòa tần suất từ.
- **Giải quyết bài toán tiếng Việt**:
  - **Cách khuyên dùng**: Dùng VLM hỗ trợ tiếng Việt tốt (như Gemini Vision, Qwen2.5-VL hoặc GPT-4o-mini) tạo caption **tiếng Việt** offline cho 50 ảnh, lưu vào file `captions.csv`.
  - **Lưu ý tính công bằng**: Dùng 1 prompt thống nhất, trung lập (ví dụ: *"Mô tả ngắn gọn trong 1–2 câu bằng tiếng Việt những gì nhìn thấy trong bức ảnh món ăn/đồ uống này: loại món, nguyên liệu chính, màu sắc, cách trình bày"*). Không viết caption theo kiểu "nhét sẵn" từ khóa của 10 câu truy vấn.
- **Tiền xử lý text tiếng Việt**: Chuyển chữ thường, bỏ dấu câu; có thể kết hợp unigram + bigram (hoặc tách từ bằng `underthesea`/`pyvi`) để cụm như `"bánh mì"`, `"màu xanh"` không bị khớp nhầm rời rạc.

### C. Về Phương pháp 2: Semantic Search với SigLIP 2
- **Chọn checkpoint nhẹ, hỗ trợ đa ngôn ngữ**:
  - Gợi ý: `google/siglip2-base-patch16-256` (nhẹ, chạy nhanh trên Colab T4 hoặc CPU) hoặc `google/siglip2-base-patch16-384` (nét hơn một chút).
- **Lưu ý kỹ thuật khi dùng SigLIP 2**:
  - Đưa text về chữ thường (lowercase) và dùng `padding="max_length"` đúng theo hướng dẫn của checkpoint SigLIP 2 trên Hugging Face.
  - Chuẩn hóa L2 (L2-normalize) cả vector ảnh và vector truy vấn rồi tính tích vô hướng (Cosine Similarity).
  - **Tính trước (pre-compute)** embedding của 50 ảnh và lưu ra file `image_embeddings.npy`. Khi tìm kiếm chỉ cần encode 1 câu truy vấn mới (< 0.2 giây).
- **Kiểm tra nhanh tiếng Việt**: Test thử 3–5 truy vấn tiếng Việt trước. Nếu tiếng Việt ổn thì dùng thẳng tiếng Việt cho cả 2 phương pháp để đồng bộ và dễ demo live.

### D. Thiết kế 10 truy vấn có chủ đích (để bài so sánh có chiều sâu)
Nên chia 10 truy vấn thành 3 nhóm:
1. **Nhóm khớp từ khóa trực diện (3 câu)** – Kỳ vọng cả 2 phương pháp đều tốt:
   - VD: *"đồ uống có màu xanh"*, *"món ăn có bánh mì và thịt"*, *"một tô mì hoặc phở nóng"*.
2. **Nhóm ngữ nghĩa / diễn đạt gián tiếp (4 câu)** – Kỳ vọng SigLIP 2 vượt trội BM25 (do lệch từ vựng với caption):
   - VD: *"món nước thanh đạm có nhiều rau"*, *"đồ ăn nhanh giòn rụm nhiều dầu mỡ"*, *"đồ uống mát lạnh giải nhiệt ngày hè"*, *"bữa sáng nhẹ nhàng có cà phê"*.
3. **Nhóm khó / bẫy ngữ nghĩa (3 câu)** – Giúp tìm ra **case hệ thống làm chưa tốt** để phân tích:
   - VD câu có phủ định: *"món ăn không có thịt"* (cả BM25 lẫn SigLIP 2 thường bị bẫy bởi từ `"thịt"` và trả về ảnh có thịt!).
   - VD chi tiết nhỏ/đặc thù món Việt: *"món cuốn chấm nước mắm"*, *"trà sữa có trân châu đen"*.

---

## 3. Gợi ý cấu trúc dự án & chỉ số đánh giá

### Cấu trúc thư mục nộp bài (ZIP)
```text
project/
├── README.md                 # Tên đề tài, thành viên, cách cài đặt & chạy
├── images/                   # 50 ảnh (001.jpg ... 050.jpg)
├── data/
│   ├── metadata.csv          # image_id, filename, source_url, category
│   ├── captions.csv          # image_id, caption_vi (sinh từ VLM)
│   └── queries.csv           # query_id, query_text, ground_truth_ids
├── embeddings/
│   └── siglip2_imgs.npy      # Embedding 50 ảnh tính sẵn
├── src/
│   ├── bm25_search.py        # Phương pháp 1
│   ├── siglip2_search.py     # Phương pháp 2
│   └── evaluate.py           # Chạy 10 truy vấn, xuất Top-5 và Hit@5
├── results/
│   └── comparison_table.md   # Bảng 10 truy vấn, Top-5, Hit@5, nhận xét lỗi
└── app.py (hoặc demo.ipynb)  # Giao diện demo trực tiếp (Gradio/Streamlit/Notebook)
```

### Chỉ số đánh giá
- **Bắt buộc**: `Hit@5` (số truy vấn có ít nhất 1 ảnh đúng trong Top-5 / 10).
- **Gợi ý thêm (rất nhẹ, tăng điểm phân tích)**: Tính thêm `MRR@5` hoặc `Precision@5` để có cơ sở giải thích **thứ hạng kết quả** khi trình bày (vì 2 phương pháp có thể cùng đạt Hit@5 nhưng thứ hạng ảnh đúng đứng #1 hay #5 lại rất khác nhau).

---

## 4. Gợi ý phân công cho nhóm 2 người & kịch bản demo 5 phút

### Phân công (đảm bảo ai cũng nắm vững phần kỹ thuật của mình)
- **Thành viên 1**:
  - Thu thập 50 ảnh + ghi nguồn (`metadata.csv`), cùng thống nhất 10 truy vấn & gán nhãn ground truth.
  - Xây dựng **Phương pháp 1 (Captioning + BM25)** và phân tích lỗi từ khóa / thiếu thông tin trong caption.
- **Thành viên 2**:
  - Xây dựng **Phương pháp 2 (SigLIP 2 + Cosine Similarity)** và lưu sẵn embedding.
  - Viết script đánh giá **Hit@5**, tổng hợp bảng so sánh và dựng giao diện demo đơn giản (Streamlit/Gradio hoặc Jupyter Notebook hiển thị song song Top-5 ảnh + điểm số + caption).

### Kịch bản demo 5 phút
1. **1 phút**: Giới thiệu bài toán, bộ 50 ảnh, quy trình gán nhãn trước khi chạy và 2 phương pháp (BM25 trên caption vs SigLIP 2).
2. **1.5 phút**: Trình bày bảng kết quả `Hit@5` của 10 truy vấn, chạy thử **1 truy vấn làm tốt** (chỉ ra lý do SigLIP 2 hoặc BM25 xếp hạng đúng).
3. **1.5 phút**: Chạy **1 truy vấn còn hạn chế** (ví dụ câu phủ định *"không có thịt"* hoặc lệch từ khóa ở BM25) và giải thích nguyên nhân kỹ thuật.
4. **1 phút**: Chạy **1 truy vấn thay đổi tại chỗ** (nhập trực tiếp vào demo) và giải thích thứ hạng Top-5 của 2 phương pháp.
