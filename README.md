## CITY SPORT STORE
## WEBSITE BÁN SẢN PHẨM THỂ THAO MANCHESTER CITY

Dự án cá nhân thuộc nội dung 5.2: Lập trình web cơ bản: Frontend/Backend và Flask

Sinh viên: Hoàng Đức Duyệt

Mã sinh viên: B26DCCN129

Lớp: T26CQHT01-B

Giảng viên hướng dẫn: Nguyễn Quang Huy

# CITY SPORT STORE

Website bán sản phẩm thể thao theo chủ đề Manchester City, được xây dựng bằng Python Flask và SQLite.

## 1. Công nghệ sử dụng

- Python
- Flask
- SQLite
- HTML5, CSS3, JavaScript
- Jinja2

## 2. Cấu trúc dự án

```text
CITY_SPORT_STORE/
├── app.py
├── database.py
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
        ├── background-etihad.png
        ├── logo-city.png
        ├── home.jpg
        ├── away.jpg
        └── training.jpg
```

## 3. Chức năng khách hàng

- Xem và tìm kiếm sản phẩm.
- Xem thông tin chi tiết sản phẩm.
- Thêm sản phẩm vào giỏ hàng.
- Cập nhật số lượng hoặc xóa sản phẩm khỏi giỏ hàng.
- Đặt hàng và xem thông tin xác nhận đơn hàng.

## 4. Chức năng quản trị

- Đăng nhập và đăng xuất Admin.
- Thống kê số lượng sản phẩm, đơn hàng và tổng giá trị đơn hàng.
- Thêm, sửa và xóa sản phẩm.
- Tìm kiếm sản phẩm và xem trước hình ảnh.
- Tìm kiếm đơn hàng và xem chi tiết đơn hàng.

## 5. Cài đặt và chạy trên Windows

1. Cài đặt Python 3.10 trở lên.
2. Tải và giải nén toàn bộ mã nguồn dự án.
3. Mở thư mục dự án.
4. Nhấp đúp vào file `start.bat` để khởi chạy chương trình.
5. Mở trình duyệt và truy cập:

```text
http://127.0.0.1:5000/
```

File `start.bat` hỗ trợ tạo môi trường ảo, cài đặt thư viện cần thiết và chạy ứng dụng.

Có thể chạy thủ công bằng các lệnh:

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe app.py
```

## 6. Tài khoản Admin demo

- Tên đăng nhập: `admin`
- Mật khẩu: `mcfc123`

Đây là tài khoản demo phục vụ quá trình trình diễn và kiểm thử dự án. Không sử dụng thông tin này cho hệ thống công khai.

## 7. Cơ sở dữ liệu

Ứng dụng sử dụng SQLite để lưu trữ dữ liệu với ba bảng chính:

- `products`: Lưu thông tin sản phẩm.
- `orders`: Lưu thông tin khách hàng và đơn hàng.
- `order_items`: Lưu chi tiết sản phẩm thuộc từng đơn hàng.

Cơ sở dữ liệu `store.db` được tự động khởi tạo khi chạy ứng dụng nếu chưa tồn tại. Khi cơ sở dữ liệu mới được tạo, chương trình sẽ thêm dữ liệu sản phẩm mẫu nếu bảng sản phẩm chưa có dữ liệu.

## 8. Ghi chú bàn giao

- Không cần đưa thư mục `venv` vào mã nguồn bàn giao.
- Giữ đầy đủ thư mục `templates/` và `static/images/`.
- Không bắt buộc tải `store.db` lên GitHub vì chương trình có thể tự khởi tạo cơ sở dữ liệu.
- Nếu cần bảo toàn dữ liệu đơn hàng mẫu, hãy bàn giao riêng file cơ sở dữ liệu phù hợp.
- Cần cài đặt Python trước khi chạy chương trình.
