# Ôn thi Cơ sở dữ liệu

Ứng dụng tự học bằng tiếng Việt với **23 trang lý thuyết, 5 chủ đề và 100 câu luyện tập**. Mở trên điện thoại hoặc máy tính, không cần tài khoản.

**[Bắt đầu ôn thi trên GitHub Pages](https://khoaibeou-kma.github.io/on-thi-co-so-du-lieu/)**

## Cách dùng

- **Lý thuyết** có mục lục, ví dụ, câu tự kiểm tra và nút mở đúng câu luyện tập. Mỗi chủ đề có thể tải về dạng Word.
- **Luyện tập** cho phép lọc theo chủ đề, bộ đề hoặc trạng thái. Khi chọn phương án, ứng dụng chấm và hiện giải thích dựa trên dữ liệu đã biên soạn.
- **Thi thử** có đồng hồ, kết quả và phần xem lại sau khi nộp. Ứng dụng chỉ đưa vào bài thi thử những câu có đáp án.
- **Thống kê & Sổ tay** theo dõi tiến độ, câu sai và lịch ôn lại. Tiến độ lưu trên trình duyệt đang dùng. Dùng mục **Sao lưu** để chuyển tiến độ giữa thiết bị, trình duyệt hoặc bản HTML mở trực tiếp.

Để học ngoại tuyến, [tải mã nguồn ZIP](https://github.com/khoaibeou-kma/on-thi-co-so-du-lieu/archive/refs/heads/main.zip), giải nén rồi mở `index.html` bằng trình duyệt. Lý thuyết, ngân hàng mặc định và file Word đã được nhúng trong HTML. Các liên kết tham khảo Google Drive cần Internet và quyền truy cập tài liệu tương ứng.

## Ngân hàng câu hỏi

Bản này có 97 câu từ **Đề thi LTCSLD** và **đề trắc nghiệm 2021** sau khi gộp câu trùng, cùng 3 câu mẫu. Có 91 câu đã có đáp án chấm điểm và 9 câu cần làm rõ. Năm câu mà ảnh đề thiếu dữ kiện được ghi riêng trong mục **Câu cần đối chiếu**.

Các nguồn và vị trí trong đề gốc được ghi ở từng câu. Lời giải là nội dung ôn tập biên soạn theo tài liệu học phần. Nếu phát hiện lỗi, [mở một Issue](https://github.com/khoaibeou-kma/on-thi-co-so-du-lieu/issues/new) và ghi mã câu hiển thị trong ứng dụng. Nút **Báo sai** lưu ghi chú trên thiết bị và cho phép xuất JSON từ tab thống kê.

## Chỉnh sửa dự án

| File | Nội dung |
| --- | --- |
| `index.html` | Ứng dụng HTML, CSS và JavaScript thuần, bao gồm dữ liệu mặc định và tài liệu Word |
| `ngan-hang-cau-hoi-csdl.json` | Dữ liệu có thể sửa và nhập lại qua nút **Nhập / Quản lý JSON** |
| `scripts/sync_bank.py` | Kiểm tra dữ liệu và đồng bộ ngân hàng từ JSON vào HTML |

Sau khi sửa câu hỏi trong JSON, chạy hai lệnh sau từ thư mục dự án. Đặt `answer` là một phần tử của `options` hoặc `null` khi chưa thể chấm.

```sh
python scripts/sync_bank.py --write
python scripts/sync_bank.py
```

GitHub Pages phục vụ trực tiếp `index.html` từ nhánh `main`. Ứng dụng không cần cài thư viện hoặc chạy bước build.
