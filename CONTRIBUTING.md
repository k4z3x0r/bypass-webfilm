# Đóng góp cho bypass-webfilm

Tạo nhánh riêng từ nhánh mặc định đã cập nhật. Ghi lại mã commit bằng `git rev-parse HEAD` và phiên bản công cụ để người khác chạy lại. Tách thay đổi theo từng lỗi và kèm ca thử tái hiện.

Dùng Node.js 22 và Python 3. Kiểm tra trong hồ sơ trình duyệt riêng. Khi có hồi quy, tắt tập lệnh và quay lại phiên bản đã kiểm chứng. Giữ nguyên thông tin tác giả.

## Kiểm tra từ thư mục gốc

```sh
node run_audit.js
python .github/check_docs.py
```

Trong đề nghị hợp nhất, ghi kết quả trước và sau, điều chưa kiểm chứng và nguồn của thư viện mới kèm giấy phép tương thích. Giữ nguyên các thông báo bản quyền. Khi cần hoàn tác, dùng `git revert <commit>` trên một nhánh mới và chạy lại các kiểm tra trên.

Đọc [hướng dẫn bảo mật](SECURITY.md) trước khi gửi dữ liệu chẩn đoán.
