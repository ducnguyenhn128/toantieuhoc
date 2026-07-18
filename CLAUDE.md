# Hệ thống tạo phiếu bài tập Toán tiểu học

Ứng dụng web nội bộ giúp giáo viên Talent Math sinh đề bài tập chuẩn chương trình, xuất phiếu .docx theo mẫu ô-li.

## Tổng quan

- **Lớp hỗ trợ**: 3, 4, 5
- **Phạm vi nội dung**: Cộng trừ, nhân chia, phân số, số thập phân, tỉ số phần trăm, hình học, chuyển động, toán lời văn
- **Định dạng xuất**: .docx (Word), phân số render xếp tầng bằng OMML, lưới ô-li dùng bảng
- **Giao diện**: Flask web + HTML/CSS/JS, chạy local trên máy (không cần internet)

## Cấu trúc thư mục

```
App_Tao_De/
├── Chay_app.bat          # Launcher Windows (1 chạm để chạy)
├── app.py                # Server Flask: 3 endpoint (/, /api/sinh_de, /api/de_theo_ky, /api/xuat)
├── worksheet.py          # Builder .docx (render phân số, ô-li, header chuẩn)
├── generators.py         # Sinh đề ngẫu nhiên 14 dạng lẻ
├── curriculum.py         # 15 mẫu đề ôn theo giai đoạn (5 kỳ × 3 lớp)
├── requirements.txt      # flask, python-docx
├── templates/
│   └── index.html        # Giao diện (3 mục: thông tin phiếu, đề ôn theo kỳ, tự sinh dạng)
├── phieu_da_tao/         # Thư mục lưu phiếu đã xuất (bị .gitignore)
└── HUONG_DAN.md          # Hướng dẫn sử dụng cho end-user
```

## 3 cách sinh đề

1. **Đề ôn theo giai đoạn** (15 mẫu chuẩn): Chọn lớp + kỳ học → tự điền **10 câu ngắn + 1 lời văn + 1 tính toán** đúng trọng tâm chương trình.
2. **Tự sinh theo dạng lẻ**: Chọn dạng (đặt tính, phân số, tỉ lệ…), số câu → thêm vào Phần 1 hoặc 2.
3. **Nhập tay**: Gõ thẳng vào ô Phần 1/2, mỗi dòng một câu.

## Tiềm năng phát triển

### Ưu tiên cao (công sức thấp, giá trị lớn)

- **Đáp án tự động**: Xuất kèm "Phiếu đáp án" cho GV — vì đề sinh bằng thuật toán nên máy biết luôn kết quả. Tiết kiệm rất nhiều thời gian chấm.
  - *Cách thực hiện*: Thêm hàm `compute_answer(question_text)` cho mỗi loại đề, xuất `.docx` riêng với tiêu đề "ĐÁP ÁN".
  
- **In nhiều phiên bản khác nhau**: Bấm 1 nút ra 30 phiếu cùng dạng nhưng khác số liệu (chống chép bài trong kiểm tra).
  - *Cách thực hiện*: Thêm field "Số phiên bản" → loop `tao_de_on()` 30 lần, zip thành 1 `.zip`.
  
- **Xuất PDF trực tiếp**: Hiện chỉ .docx; thêm nút xuất PDF (có thể dùng `python-pptx` hoặc libreoffice headless).
  - *Cách thực hiện*: Thêm endpoint `/api/xuat_pdf`, chuyển .docx → PDF server-side hoặc client-side.

### Mức độ trung bình (phân hóa học sinh)

- **Hồ sơ học sinh + phân hóa**: Lưu trình độ từng em theo chủ đề, tự đề xuất mức độ (cơ bản / nâng cao) và trộn đề vừa sức.
  - *Cách thực hiện*: Thêm module `student_profile.py`, lưu SQLite hoặc JSON với (student_id, topic, level_estimated), tuỳ chỉnh `curriculum.py` để gọi `tao_de_on(lop, ky, level="coban|nang_cao")`.
  
- **Ba mức độ cho mỗi dạng**: Gắn nhãn nhận biết / thông hiểu / vận dụng cho mỗi generator, cho chọn tỉ lệ → ma trận đề chuẩn đánh giá năng lực.
  - *Cách thực hiện*: Mở rộng `generators.py` với `basic_`, `medium_`, `advanced_` variants từng dạng; thêm endpoint chọn tỉ lệ.
  
- **Bám bộ sách cụ thể**: Map nội dung theo tuần/bài của Cánh Diều / Kết nối / Chân trời để ra đề đúng tiến độ lớp.
  - *Cách thực hiện*: Tạo `bookseries.py` với mapping tuần → dạng bài, gọi từ app khi GV chọn "tuần X, bộ sách Y".

### Tham vọng hơn (mở rộng phạm vi)

- **Nối AI thật để sinh bài lời văn đa dạng**: Thay vì mẫu cố định (cửa hàng bán đường), sinh theo chủ đề (Tết, mùa hè, thể thao, môi trường) bằng gọi Claude API.
  - *Cách thực hiện*: Thêm endpoint `/api/sinh_bai_ai` gọi `anthropic.Client()`, nhập mô tả → ChatGPT/Claude tạo 5 bài lời văn từ nó.
  
- **Mở rộng sang Tiếng Việt & Tiếng Anh tiểu học**: Dùng cùng khung phiếu (luyện từ, chính tả, đọc hiểu, trang trí).
  - *Cách thực hiện*: Tạo `generators_vietnamese.py`, `generators_english.py`, chọn môn trong app.
  
- **Web công khai + thị trường**: Đưa lên hosting (Vercel, Render), chia sẻ với giáo viên khác (miễn phí hoặc freemium), thu phí premium (lưu hồ sơ, AI mở rộng).
  - *Cách thực hiện*: Thêm auth (Google SSO), database (PostgreSQL), thống kê lỗi thường gặp, thư viện đề chia sẻ.

## Khuyến nghị tiếp theo

**Nếu chọn 1 tính năng để làm tiếp:** Đáp án tự động — công sức thấp, dùng lại ngay cơ chế sinh đề hiện có, giá trị thực tế lớn nhất cho GV.

**Nếu có kế hoạch dài hạn:** Bắt đầu phân hóa (hồ sơ học sinh) → mở AI → web công khai. Mỗi bước làm chắc trước khi qua bước sau.

## Ghi chú kỹ thuật

- **Phân số**: Dùng OMML (Office Math Markup Language) — Word renderer xếp tầng tự động.
- **Regex phân số an toàn**: Đã kiểm tra không bắt nhầm `km/giờ`, ngày tháng, số thập phân.
- **Các pool dạng bài tách rõ ràng**: Dễ mở rộng `generators.py` thêm loại mới.
- **Curriculum map chi tiết**: 15 mẫu đã code + test 200 lần mỗi mẫu → sạch.

---

*Cập nhật: 2026-07-18 | Branch: master | Commit: 94e8d58*
