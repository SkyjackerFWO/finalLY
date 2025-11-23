# Luxury Furniture Website 🛋️

Website bán nội thất cao cấp được xây dựng bằng Flask (Python) với đầy đủ các tính năng giỏ hàng, thanh toán, và logging.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 🎯 Tính năng

- ✅ **Quản lý Giỏ hàng** - Thêm, xóa, cập nhật sản phẩm
- ✅ **Thanh toán** - Xử lý đơn hàng với logging chi tiết
- ✅ **Slider Sản phẩm** - Sản phẩm mới & phổ biến
- ✅ **Form Liên hệ** - Lưu thông tin khách hàng
- ✅ **Session Management** - Bảo mật giỏ hàng
- ✅ **Real-time Logging** - Theo dõi mọi hoạt động
- ✅ **Responsive Design** - Giao diện đẹp trên mọi thiết bị

## 🚀 Cài đặt nhanh

### Trên macOS/Linux:

**Cách 1: Script đầy đủ (khuyên dùng)**
```bash
git clone https://github.com/your-username/luxury-furniture.git
cd luxury-furniture
chmod +x setup.sh && ./setup.sh
```

**Cách 2: One-liner siêu nhanh** ⚡
```bash
git clone https://github.com/your-username/luxury-furniture.git && cd luxury-furniture && python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt && python3 app.py
```

### Trên Windows:

```bash
# Clone repository
git clone https://github.com/your-username/luxury-furniture.git
cd luxury-furniture

# Chạy script tự động
setup.bat
```

**Xong!** 🎉 Website sẽ tự động chạy tại: http://localhost:5000

## 📋 Yêu cầu hệ thống

- Python 3.8 trở lên
- pip (Python package manager)
- Git

## 🛠️ Cài đặt thủ công (nếu cần)

### 1. Clone repository

```bash
git clone https://github.com/your-username/luxury-furniture.git
cd luxury-furniture
```

### 2. Tạo virtual environment

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Cài đặt dependencies

```bash
pip install -r requirements.txt
```

### 4. Chạy ứng dụng

```bash
python app.py
```

### 5. Truy cập website

Mở trình duyệt và truy cập: http://localhost:5000

## 📁 Cấu trúc Project

```
luxury-furniture/
├── app.py                 # Backend Flask
├── templates/
│   └── index.html        # Frontend template
├── requirements.txt      # Python dependencies
├── setup.sh             # Auto setup script (Mac/Linux)
├── setup.bat            # Auto setup script (Windows)
├── app.log              # Log file (tự động tạo)
├── contacts.json        # Contact form data (tự động tạo)
├── README.md            # Documentation
└── SCRIPT_THUYET_TRINH.md  # Presentation script
```

## 🎨 Screenshots

### Trang chủ
![Homepage](https://via.placeholder.com/800x400?text=Homepage+Screenshot)

### Giỏ hàng
![Cart](https://via.placeholder.com/800x400?text=Shopping+Cart+Screenshot)

### Thanh toán
![Checkout](https://via.placeholder.com/800x400?text=Checkout+Screenshot)

## 💻 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Trang chủ |
| POST | `/api/cart/add` | Thêm sản phẩm vào giỏ |
| GET | `/api/cart/get` | Lấy thông tin giỏ hàng |
| POST | `/api/cart/update` | Cập nhật số lượng |
| POST | `/api/cart/remove` | Xóa sản phẩm |
| POST | `/api/cart/checkout` | Thanh toán |
| POST | `/api/contact` | Gửi form liên hệ |

## 🔧 Công nghệ sử dụng

### Backend
- **Flask 3.0.0** - Web framework
- **Python 3.8+** - Programming language
- **Jinja2** - Template engine
- **Logging** - Activity tracking

### Frontend
- **HTML5** - Markup
- **CSS3** - Styling
- **JavaScript (ES6+)** - Interactivity
- **Fetch API** - AJAX requests

## 📊 Logging

Ứng dụng tự động ghi log các hoạt động:

- 🚀 Khởi động server
- 📱 Truy cập trang
- ➕ Thêm sản phẩm
- 🔄 Cập nhật số lượng
- ❌ Xóa sản phẩm
- 💰 Thanh toán
- 📧 Form liên hệ

Log được lưu vào file `app.log` và hiển thị trên console.

## 🚀 Hướng phát triển

- [ ] Tích hợp Database (PostgreSQL/MySQL)
- [ ] User Authentication (Login/Register)
- [ ] Payment Gateway (VNPay, MoMo)
- [ ] Admin Dashboard
- [ ] Product Search & Filter
- [ ] Product Reviews & Ratings
- [ ] Email Notifications
- [ ] Order History
- [ ] Wishlist
- [ ] Multi-language Support

## 🤝 Đóng góp

Mọi đóng góp đều được chào đón! Vui lòng:

1. Fork repository
2. Tạo branch mới (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Mở Pull Request

## 📝 License

Project này được phân phối dưới giấy phép MIT. Xem file `LICENSE` để biết thêm chi tiết.

## 👤 Tác giả

**Your Name**

- GitHub: [@your-username](https://github.com/your-username)
- Email: your.email@example.com

## 🙏 Acknowledgments

- Design inspiration từ các website nội thất cao cấp
- Icons và images từ các nguồn free/royalty-free
- Flask documentation và community

## 📞 Liên hệ & Hỗ trợ

Nếu bạn gặp vấn đề hoặc có câu hỏi:

- 📧 Email: your.email@example.com
- 🐛 Issues: [GitHub Issues](https://github.com/your-username/luxury-furniture/issues)
- 💬 Discussions: [GitHub Discussions](https://github.com/your-username/luxury-furniture/discussions)

---

**⭐ Nếu project này hữu ích, hãy cho một star nhé!**

Made with ❤️ by [Your Name]
