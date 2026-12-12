# Tìm kiếm ảnh món ăn và đồ uống Việt Nam bằng mô tả tiếng Anh

## Thông tin đề tài

- **Đề tài:** Tìm kiếm ảnh món ăn và đồ uống Việt Nam bằng mô tả tiếng Anh.
- **Thành viên:**23520368 Lương Quang Duy - 23521101 Trần Minh Nhất

## Phương pháp

Cả hai phương pháp dùng cùng 50 ảnh và 10 truy vấn tiếng Anh, trả về 5 ảnh đứng đầu:

1. **Florence-2 + BM25 + synonym expansion:** Florence-2 tạo caption tiếng Anh; BM25 xếp hạng caption sau khi mở rộng từ đồng nghĩa cố định.
2. **SigLIP 2:** mã hóa trực tiếp truy vấn và ảnh rồi xếp hạng theo cosine similarity, không dùng caption.

## Cài đặt và chạy

Yêu cầu Python 3.10–3.12 (Florence-2 được ghim với Transformers 4.50.3).

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Chạy web demo:

```bash
streamlit run app.py
```

Tạo lại bảng đánh giá:

```bash
python src/evaluate.py
```

Để tạo lại caption Florence-2 hoặc vector ảnh SigLIP 2:

```bash
python src/generate_florence_captions.py
python -m src.siglip2_search
```

Lần đầu chạy hai model, máy cần tải model từ Hugging Face. Bộ caption Florence-2 và vector SigLIP đã chuẩn bị sẵn trong dự án để chạy demo/evaluation mà không cần tạo lại.

## Dữ liệu và đánh giá

- 50 ảnh được gán ID duy nhất: `001–020` món ăn, `021–035` đồ uống, `036–050` đồ ăn nhanh.
- `data/metadata.csv` lưu ID, đường dẫn, tên món và cột nguồn ảnh. **URL nguồn ảnh (GOOGLE)**, cần nhóm bổ sung trước khi nộp.
- `data/queries.csv` có 10 truy vấn và ID ảnh phù hợp đã gán thủ công.
- `results/comparison_table.md` chứa kết quả top 5 của cả hai phương pháp, Hit@5 và nhận xét case Q08.
- Kết quả hiện tại trên 10 truy vấn: Florence-2 + BM25 đạt Hit@5 **8/10**; SigLIP 2 đạt **9/10**. Đây là đánh giá nhỏ với nhãn thủ công.
- Q08 (“A dish or snack with no visible meat”) là case thất bại: cả hai phương pháp đều không trả ảnh phù hợp trong top 5. Truy vấn phủ định làm BM25 vẫn khớp các từ về thịt trong caption; SigLIP cũng không bảo đảm điều kiện “không có thịt”.

## Đóng gói bài nộp

Sau khi điền tên thành viên trong README và nguồn ảnh trong `data/metadata.csv`, chạy:

```bash
python src/package_submission.py
```

Script sẽ tạo `submission.zip` và dừng nếu thiếu nguồn ảnh hoặc file cần thiết.
