# Kế hoạch Go-Live: App Tạo Phiếu Bài Tập → de.talentmath.vn

Hướng đã chốt: **deploy app trên Vercel** (hỗ trợ Flask tốt nhất), **DNS quản lý ở Netlify** (site talentmath.vn đang ở đó) — chỉ thêm 1 CNAME cho subdomain `de.talentmath.vn` trỏ sang Vercel. Site chính talentmath.vn không bị đụng vào.

---

## ✅ Đã làm xong (trong code)

- **`App_Tao_De/app.py`**
  - Thêm cổng đăng nhập: route `/login`, `/logout`, `before_request` chặn truy cập khi chưa đăng nhập.
  - **Cổng đăng nhập chỉ bật khi có biến môi trường `APP_PASSWORD`.** Nếu không set (như khi chạy local qua `Chay_app.bat`), app hoạt động y như cũ, không cần đăng nhập — không ảnh hưởng gì tới cách dùng hiện tại trên máy.
  - `api_xuat()` build file `.docx` thẳng vào bộ nhớ (`BytesIO`) thay vì ghi ra `phieu_da_tao/` rồi đọc lại → chạy được trên serverless (Vercel không cho ghi ổ đĩa). Khi chạy **local** vẫn tự lưu thêm 1 bản vào `phieu_da_tao/` để xem lại lịch sử như trước; khi chạy **trên Vercel** (biến môi trường `VERCEL` được Vercel tự set) thì bỏ qua bước ghi đĩa, không lỗi.
  - Cookie session: `HttpOnly` luôn bật; `Secure` chỉ bật khi chạy trên Vercel (tránh vỡ khi test local qua `http://`).
- **`App_Tao_De/templates/login.html`** — trang đăng nhập đơn giản, đồng bộ giao diện với trang chính.
- **`App_Tao_De/vercel.json`** — khai báo giới hạn thời gian chạy function (10 giây, dư dùng vì sinh 1 file docx chỉ mất chưa tới 1 giây).
- **Đã test cục bộ** (Flask test client, mô phỏng cả 2 trường hợp):
  - Không set `APP_PASSWORD` → vào thẳng trang chính, sinh phiếu, lưu lịch sử — y như hiện tại. ✅
  - Set `APP_PASSWORD` + `VERCEL=1` (mô phỏng môi trường Vercel) → chưa đăng nhập bị chặn redirect `/login`; sai mật khẩu báo lỗi; đúng mật khẩu vào được; sinh phiếu qua `BytesIO` không ghi đĩa; logout bị chặn lại. ✅

---

## 🔲 Còn lại — các bước Duc cần tự làm (cần tài khoản/quyền truy cập ngoài)

### 1. Đẩy code lên GitHub
Tạo repo (hoặc dùng repo hiện có của project), push toàn bộ thư mục lên GitHub — Vercel deploy qua kết nối GitHub.

### 2. Tạo project trên Vercel
- Đăng ký/đăng nhập [vercel.com](https://vercel.com) bằng GitHub.
- **Import repo**, khi được hỏi **Root Directory** → chọn `App_Tao_De` (quan trọng: vì `app.py` nằm trong thư mục con này, không phải ở gốc repo — chọn đúng Root Directory thì Vercel tự nhận diện Flask, không cần cấu hình gì thêm).

### 3. Set biến môi trường trên Vercel
Vào **Project Settings → Environment Variables**, thêm:
- `APP_PASSWORD` — mật khẩu chung chia cho giáo viên (khuyên ≥ 12 ký tự, có số/ký tự đặc biệt).
- `SECRET_KEY` — chuỗi ngẫu nhiên dài. Tạo bằng lệnh:
  ```
  python3 -c "import secrets; print(secrets.token_hex(32))"
  ```

### 4. Deploy & test trên link tạm
Vercel tự deploy ra `<tên-project>.vercel.app`. Vào link này test kỹ trước khi gắn domain thật:
- Đăng nhập bằng `APP_PASSWORD` đã set.
- Sinh thử 1 phiếu, tải file `.docx`, mở ra kiểm tra ô-li/phân số hiển thị đúng như bản chạy local.

### 5. Gắn domain `de.talentmath.vn`
- Trên Vercel: **Project Settings → Domains** → thêm `de.talentmath.vn`. Vercel sẽ hiện giá trị CNAME cần trỏ tới (dạng `cname.vercel-dns.com`).
- Sang **Netlify** (nơi đang quản lý DNS của talentmath.vn): **site talentmath.vn → Domain management → DNS records** → thêm 1 **CNAME record**: host `de`, value = giá trị Vercel vừa cho. **Không sửa/xoá bất kỳ record nào khác** của site chính.
- Đợi DNS cập nhật (thường vài phút, tối đa ~1 giờ), Vercel tự cấp HTTPS cho subdomain.

### 6. Chia sẻ cho giáo viên
Gửi link `https://de.talentmath.vn` + mật khẩu qua kênh nội bộ (Zalo/email riêng tư), không đăng công khai.

---

## Checklist tổng hợp

- [x] Sửa `app.py`: thêm login gate (tắt mặc định khi không set `APP_PASSWORD`)
- [x] Sửa `api_xuat()`: build docx qua `BytesIO`, không phụ thuộc ghi đĩa trên serverless
- [x] Tạo `templates/login.html`
- [x] Tạo `vercel.json`
- [x] Test local: cả 2 kịch bản (có/không `APP_PASSWORD`) đều chạy đúng
- [ ] Push code lên GitHub
- [ ] Tạo project Vercel, chọn Root Directory = `App_Tao_De`
- [ ] Set `APP_PASSWORD` + `SECRET_KEY` trong Environment Variables
- [ ] Deploy, test kỹ trên link `.vercel.app`
- [ ] Thêm domain `de.talentmath.vn` trong Vercel
- [ ] Thêm CNAME record tương ứng trong Netlify DNS (site talentmath.vn)
- [ ] Verify HTTPS hoạt động trên `de.talentmath.vn`
- [ ] Chia link + mật khẩu cho giáo viên

---

## Giới hạn cần biết (gói free của Vercel)

- Timeout 10 giây/request — dư dùng, sinh 1 phiếu chỉ mất dưới 1 giây.
- Không lưu lịch sử file trên server khi chạy trên Vercel (mỗi lần tải là build mới trong bộ nhớ). Muốn giữ lịch sử thì cần thêm storage ngoài (Vercel Blob/S3) — chưa cần làm ngay.
- Cold start nhẹ nếu lâu không ai dùng — không ảnh hưởng nhiều với app dùng vài lần/ngày.
- Rate limit chống spam mật khẩu: chưa làm (vì bộ đếm trong RAM không đáng tin cậy trên serverless đa instance). Với vài giáo viên dùng nội bộ, mật khẩu đủ mạnh là đủ an toàn ở bước đầu; nếu sau này thấy có truy cập lạ thì mới cần thêm Redis (Upstash) làm bộ đếm dùng chung.

---

*Tài liệu tham khảo: [Deploy a Flask app on Vercel](https://vercel.com/docs/frameworks/backend/flask), [Vercel Functions Limits](https://vercel.com/docs/functions/limitations)*
