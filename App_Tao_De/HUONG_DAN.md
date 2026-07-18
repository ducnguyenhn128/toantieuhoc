# Ứng dụng tạo phiếu bài tập Toán tiểu học

Nhập đề trực tiếp **hoặc** chọn dạng bài để tự sinh đề ngẫu nhiên (lớp 3–4–5),
rồi xuất phiếu **.docx** theo đúng mẫu phiếu 2 phần (trả lời ngắn + lưới ô li).

## Cách chạy (Windows)

Bấm đúp vào **`Chay_app.bat`**. Lần đầu nó sẽ tự cài thư viện cần thiết, sau đó
trình duyệt tự mở trang `http://127.0.0.1:5000`. Để tắt: đóng cửa sổ đen.

> Cần đã cài **Python 3** (khi cài nhớ tích *Add Python to PATH*).
> Nếu không tự chạy được, mở terminal trong thư mục này rồi gõ: `python app.py`

## Cách dùng

1. **Thông tin phiếu** — sửa tiêu đề, tên trường.
2. **Đề ôn theo giai đoạn** (gợi ý sẵn) — chọn **Lớp** (3/4/5) và **Giai đoạn**
   (giữa kì 1, cuối kì 1, giữa kì 2, cuối kì 2, ôn hè), bấm *Tạo đề ôn*. App tự
   điền cả phiếu: **10 câu trả lời ngắn + 2 bài tự luận** (1 giải toán lời văn,
   1 bài tính toán) đúng trọng tâm giai đoạn đó. Bấm lại để đổi bộ đề khác.
3. **Tự sinh đề theo dạng** — chọn dạng bài lẻ, số câu, bấm *Sinh đề ➜ thêm vào*.
4. **Nhập tay** — gõ thẳng vào ô Phần 1 / Phần 2, mỗi dòng một câu. Có thể trộn
   cả ba cách trên.
5. Bấm **Xuất phiếu .docx**. File tải về, đồng thời lưu tại thư mục
   `phieu_da_tao/`.

- **Phần 1** = câu trả lời ngắn, có ô gạch chân "Đáp số" bên phải.
- **Phần 2** = bài giải, bên dưới mỗi đề là lưới ô li để học sinh trình bày.

## Sinh đề bằng AI (ý tưởng tự do)

Bộ sinh sẵn có phủ các dạng phổ biến lớp 3–4–5. Với những đề mới lạ hơn
(đố vui, toán tư duy, đề theo chủ đề riêng), mô tả ý tưởng cho trợ lý trong
Cowork — trợ lý sẽ soạn danh sách câu hỏi để bạn dán vào ô Phần 1/Phần 2, hoặc
xuất thẳng file .docx.

## Các dạng bài có sẵn (mục "Tự sinh đề theo dạng")

- **Lớp 3:** đặt tính cộng/trừ, nhân chia trong bảng, tìm x, giải toán lời văn.
- **Lớp 4:** đặt tính số lớn, tìm hai số (tổng–hiệu, tổng–tỉ), phân số, lời văn.
- **Lớp 5:** cộng/trừ & nhân/chia số thập phân, tỉ số phần trăm, hình học, lời văn.

## 15 mẫu đề ôn theo giai đoạn (mục "Đề ôn theo giai đoạn")

Mỗi lớp có 5 giai đoạn, nội dung bám trọng tâm chương trình:

- **Lớp 3:** GK1 cộng trừ trong 1000 · bảng nhân chia · tìm x · gấp/giảm; CK1
  thêm nhân/chia, đổi đơn vị, rút về đơn vị; GK2 số đến 10000, diện tích; CK2 số
  đến 100000, làm tròn, tiền Việt Nam; Hè tổng ôn.
- **Lớp 4:** GK1 hàng–lớp, so sánh số lớn, trung bình cộng, đổi đơn vị; CK1 thêm
  diện tích hình bình hành/thoi, tính thuận tiện; GK2 dấu hiệu chia hết, phân số
  (rút gọn, quy đồng, so sánh, cộng trừ); CK2 nhân chia phân số, tìm phân số của
  một số, tổng–tỉ; Hè tổng ôn.
- **Lớp 5:** GK1 ôn phân số + số thập phân (cộng trừ, so sánh, đổi đơn vị); CK1
  nhân chia thập phân, tỉ số phần trăm; GK2 diện tích tam giác/thang/tròn, số đo
  thời gian; CK2 thể tích, chuyển động đều; Hè tổng ôn.

> Các file mẫu sẵn trong `phieu_da_tao/` (ví dụ `MAU_de_on_lop3_CK1.docx`).

## Tệp trong thư mục

| Tệp | Vai trò |
|-----|---------|
| `Chay_app.bat` | Bấm đúp để chạy |
| `app.py` | Máy chủ web nội bộ |
| `generators.py` | Bộ sinh đề ngẫu nhiên theo dạng lẻ |
| `curriculum.py` | 15 mẫu đề ôn theo giai đoạn (chương trình 3-4-5) |
| `worksheet.py` | Tạo file .docx theo mẫu phiếu ô li |
| `templates/index.html` | Giao diện |
| `phieu_da_tao/` | Nơi lưu các phiếu đã xuất |
