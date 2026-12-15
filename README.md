# MCFC SPORT STORE

Website bán sản phẩm thể thao theo chủ đề Manchester City, xây dựng bằng Python Flask và SQLite.

## 1. Công nghệ sử dụng

- Python và Flask
- SQLite
- HTML5, CSS3, JavaScript
- Jinja2

## 2. Cấu trúc dự án

```text
MCFC_SPORT_STORE/
├── app.py
├── database.py
├── store.db
├── requirements.txt
├── start.bat
├── README.md
├── .gitignore
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── detail.html
│   ├── cart.html
│   ├── login.html
│   ├── admin.html
│   ├── success.html
│   └── order_detail.html
└── static/
    ├── style.css
    └── images/
        ├── home.jpg
        ├── away.jpg
        └── khăn.jpg
```

## 3. Chức năng khách hàng

- Xem và tìm kiếm sản phẩm.
- Xem chi tiết sản phẩm.
- Thêm sản phẩm vào giỏ hàng.
- Cập nhật số lượng hoặc xóa sản phẩm khỏi giỏ.
- Đặt hàng và xem thông tin xác nhận.

## 4. Chức năng quản trị

- Đăng nhập và đăng xuất Admin.
- Thống kê sản phẩm, đơn hàng và tổng giá trị đơn hàng.
- Thêm, sửa và xóa sản phẩm.
- Tìm kiếm sản phẩm và xem trước ảnh.
- Tìm kiếm đơn hàng và xem chi tiết đơn hàng.

## 5. Cài đặt và chạy trên Windows

1. Cài Python 3.10 trở lên và bảo đảm lệnh `python` dùng được trong CMD/PowerShell.
2. Giải nén toàn bộ thư mục dự án.
3. Nhấp đúp `start.bat`. File này sẽ tạo môi trường ảo `venv` nếu chưa có, cài thư viện trong `requirements.txt`, rồi chạy ứng dụng.
4. Mở trình duyệt tại `http://127.0.0.1:5000/`.

Có thể chạy thủ công bằng các lệnh sau tại thư mục dự án:

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe app.py
```

## 6. Tài khoản Admin demo

- Tên đăng nhập: `admin`
- Mật khẩu: `mcfc123`

Đây là thông tin demo cho bản chạy cục bộ trong phạm vi bài tập. Không sử dụng nguyên trạng cho hệ thống công khai.

## 7. Cơ sở dữ liệu

Ứng dụng sử dụng file `store.db`, gồm ba bảng:

- `products`: thông tin sản phẩm.
- `orders`: thông tin đơn hàng và khách hàng.
- `order_items`: sản phẩm, số lượng và đơn giá thuộc từng đơn hàng.

Giữ nguyên `store.db` khi bàn giao để bảo toàn dữ liệu mẫu và đơn hàng đã có. Không mở hoặc chỉnh sửa file này bằng trình soạn thảo văn bản.

## 8. Ghi chú bàn giao

- Không cần đưa thư mục `venv` vào gói nộp; `start.bat` sẽ tạo môi trường mới trên máy Windows.
- Giữ đầy đủ thư mục `static/images/` để hình ảnh sản phẩm hiển thị.
- Nếu cần làm mới môi trường, chỉ xóa `venv`; không xóa `store.db`.
