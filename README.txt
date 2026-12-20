# Hệ thống đăng ký học phần sử dụng RabbitMQ

## 1. Giới thiệu

Dự án xây dựng hệ thống đăng ký học phần theo kiến trúc Publisher–Subscriber sử dụng Python và RabbitMQ.

Khi sinh viên đăng ký học phần, chương trình Publisher gửi thông báo đến RabbitMQ. Ba chương trình Subscriber nhận thông báo và thực hiện các chức năng độc lập:

- **Email Subscriber:** Gửi email xác nhận đăng ký.
- **Tuition Subscriber:** Tính học phí theo số tín chỉ.
- **Timetable Subscriber:** Cập nhật thời khóa biểu.

## 2. Cấu trúc dự án

```text
rabbitmq/
├── registration.py
├── email.py
├── tuition.py
├── timetable.py
└── README.md
```

## 3. Kết quả thực hiện

Sau khi đăng ký một học phần, cả ba Subscriber đều nhận được thông báo.

**Email Subscriber:**

```text
Đã gửi email cho SV001 đăng ký học phần INT3202
```

**Tuition Subscriber:**

```text
Học phí SV001: 3 × 500.000 = 1.500.000 VNĐ
```

**Timetable Subscriber:**

```text
Thời khóa biểu:
- INT3202
```

## 4. Các chức năng đã thực hiện

- Phân phối thông báo đến nhiều Subscriber thông qua Fanout Exchange.
- Mỗi Subscriber sử dụng một hàng đợi riêng.
- Lưu trữ thông báo khi Subscriber tạm dừng hoạt động.
- Cho phép gửi lại thông báo đăng ký cũ.
- Sử dụng mã thông báo duy nhất để tránh tính học phí trùng lặp.
- Có thể bổ sung Subscriber mới mà không cần sửa Publisher.

## 5. Công nghệ sử dụng

- Python
- RabbitMQ
- Pika
- SQLite
- Docker

## 6. Cách chạy chương trình

Cài đặt thư viện:

```bash
pip install pika
```

Khởi chạy RabbitMQ, sau đó mở các Terminal riêng:

```bash
python email.py
python tuition.py
python timetable.py
python registration.py
```

Chạy ba Subscriber trước, sau đó chạy Publisher để thực hiện đăng ký học phần.
