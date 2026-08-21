# Ứng dụng tạo phiếu bài tập Toán tiểu học

Nhập đề trực tiếp **hoặc** chọn dạng bài để tự sinh đề ngẫu nhiên (lớp 3–4–5),
rồi xuất phiếu **.docx** theo đúng mẫu phiếu 2 phần (trả lời ngắn + lưới ô li).

## Cách chạy

Ứng dụng có **3 file khởi động riêng cho 3 hệ điều hành** (cùng logic, khác cú pháp):

| Hệ điều hành | File khởi động | Cách chạy |
|--------------|----------------|-----------|
| **Windows** | `Chay_app.bat` | Bấm đúp |
| **macOS** | `Chay_app.command` | Bấm đúp trong Finder |
| **Ubuntu / Linux** | `Chay_app.sh` | Mở Terminal, chạy `./Chay_app.sh` |

> Cần đã cài **Python 3**.

### Windows
Bấm đúp vào **`Chay_app.bat`**. Lần đầu nó sẽ tự cài thư viện cần thiết, sau đó
trình duyệt tự mở trang `http://127.0.0.1:5000`. Để tắt: đóng cửa sổ đen.

> Khi cài Python nhớ tích *Add Python to PATH*.
> Nếu không tự chạy được, mở terminal trong thư mục này rồi gõ: `python app.py`

### macOS
Bấm đúp vào **`Chay_app.command`** trong Finder. Lần đầu:
- Nếu macOS báo *"cannot be opened because it is from an unidentified developer"*:
  bấm chuột phải (hoặc Control + click) vào file → chọn **Open** → bấm **Open**
  trong hộp thoại. Lần sau sẽ không hỏi nữa.
- Nếu Terminal mở nhưng báo *permission denied*: mở Terminal và chạy 1 lần lệnh
  cấp quyền thực thi:
  ```bash
  chmod +x Chay_app.command
  ```

### Ubuntu / Linux
Mở Terminal trong thư mục `App_Tao_De` rồi chạy:
```bash
./Chay_app.sh
```
Nếu báo *permission denied*, cấp quyền thực thi 1 lần:
```bash
chmod +x Chay_app.sh
```

> Cài Python nếu chưa có: `sudo apt update && sudo apt install -y python3 python3-pip`

### Cách chạy dự phòng (mọi hệ điều hành)
Mở Terminal / Command Prompt trong thư mục `App_Tao_De` rồi chạy:
```bash
python run.py        # hoặc: python3 run.py
```
File `run.py` là launcher Python thuần, chạy được trên cả Windows, macOS, Ubuntu.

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

## Quy tắc khi sửa file khởi động (QUAN TRỌNG)

Có **3 file khởi động** cho 3 hệ điều hành, logic phải **giống hệt nhau**:

| Hệ điều hành | File |
|--------------|------|
| Windows | `Chay_app.bat` |
| macOS | `Chay_app.command` |
| Ubuntu / Linux | `Chay_app.sh` |

> ⚠️ **Khi sửa (cài thư viện, đổi lệnh, thêm bước...) một file bất kỳ,
> PHẢI cập nhật cả 3 file còn lại** để logic đồng bộ. File `run.py` (launcher
> Python dự phòng) cũng cần cập nhật tương ứng nếu logic khởi động thay đổi.

## Tệp trong thư mục

| Tệp | Vai trò |
|-----|---------|
| `Chay_app.bat` | Khởi động trên **Windows** (bấm đúp) |
| `Chay_app.command` | Khởi động trên **macOS** (bấm đúp trong Finder) |
| `Chay_app.sh` | Khởi động trên **Ubuntu/Linux** (chạy trong Terminal) |
| `run.py` | Launcher Python đa nền tảng (dự phòng, mọi hệ điều hành) |
| `app.py` | Máy chủ web nội bộ |
| `generators.py` | Bộ sinh đề ngẫu nhiên theo dạng lẻ |
| `curriculum.py` | 15 mẫu đề ôn theo giai đoạn (chương trình 3-4-5) |
| `worksheet.py` | Tạo file .docx theo mẫu phiếu ô li |
| `templates/index.html` | Giao diện |
| `phieu_da_tao/` | Nơi lưu các phiếu đã xuất |
