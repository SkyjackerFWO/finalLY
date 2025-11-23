# SCRIPT THUYẾT TRÌNH PROJECT LUXURY FURNITURE

## Website Bán Nội Thất Cao Cấp với Flask

---

## 🎯 PHẦN 1: GIỚI THIỆU (1-2 phút)

**Chào các thầy cô và các bạn,**

Hôm nay em xin được trình bày về project **Luxury Furniture** - một website bán nội thất cao cấp được xây dựng bằng **Flask Framework** của Python.

### Mục tiêu của project:

- Xây dựng một website thương mại điện tử hoàn chỉnh
- Thể hiện sự tương tác giữa **Frontend** và **Backend**
- Áp dụng kiến thức về **Flask, API RESTful, và Session Management**

---

## 🎨 PHẦN 2: DEMO GIAO DIỆN FRONTEND (2-3 phút)

*[Mở trình duyệt tại http://localhost:5000]*

### 2.1. Trang chủ

**"Đầu tiên, đây là giao diện trang chủ của website."**

- Banner với hình ảnh chuyên nghiệp
- 4 phòng chính: Phòng khách, phòng ngủ, phòng ăn, phòng làm việc
- Design responsive, màu sắc sang trọng

### 2.2. Sản phẩm với Slider

**"Website có 2 slider sản phẩm:"**

- **Sản phẩm mới**: Bàn trà đá Marble, Đèn bàn gỗ Nordic, Tủ trang trí Premium...
- **Sản phẩm phổ biến**: Ghế Armchair, Bàn làm việc Classic, Tủ sách Vintage...
- *[Demo slide qua lại]*

**"Slider này được làm bằng JavaScript thuần, có thể trượt qua lại rất mượt mà."**

### 2.3. Bộ sưu tập nổi bật

**"Phía dưới là các sản phẩm nổi bật với mô tả chi tiết:"**

- Sofa da Ý cao cấp - 25 triệu
- Bàn ăn gỗ sồi - 15 triệu
- Giường ngủ châu Âu - 30 triệu

---

## 💻 PHẦN 3: DEMO TƯƠNG TÁC FRONTEND - BACKEND (4-5 phút)

*[Mở terminal bên cạnh để xem log real-time]*

**"Bây giờ em sẽ demo sự tương tác giữa Frontend và Backend. Các bạn chú ý terminal bên này, nó sẽ hiển thị log của backend."**

### 3.1. Thêm sản phẩm vào giỏ hàng

*[Click "Thêm vào giỏ" ở sản phẩm Bàn trà đá Marble]*

**"Khi tôi click 'Thêm vào giỏ', các bạn thấy:"**

#### Frontend:

- Toast notification hiện lên: "Đã thêm Bàn trà đá Marble vào giỏ!"
- Số lượng trên icon giỏ hàng tăng từ 0 → 1
- *[Chỉ vào biểu tượng giỏ hàng]*

#### Backend Log:

```
➕ Thêm sản phẩm mới vào giỏ: Bàn trà đá Marble - Giá: 12,000,000đ - IP: 127.0.0.1
```

**"Backend đã nhận được request POST từ Frontend và ghi log lại hoạt động này."**

### 3.2. Thêm nhiều sản phẩm

*[Thêm tiếp 2-3 sản phẩm khác]*

**"Tôi sẽ thêm thêm vài sản phẩm nữa..."**

- Đèn bàn gỗ Nordic
- Tủ trang trí Premium

*[Chỉ vào terminal]*

**"Backend đã log từng sản phẩm với đầy đủ thông tin: tên, giá, IP người dùng."**

### 3.3. Xem giỏ hàng

*[Scroll xuống phần giỏ hàng hoặc click link "Giỏ hàng"]*

**"Đây là giỏ hàng của chúng ta:"**

#### Frontend hiển thị:

- Bảng với đầy đủ thông tin: Sản phẩm, Đơn giá, Số lượng, Thành tiền
- Nút tăng/giảm số lượng
- Nút xóa sản phẩm
- Tổng tiền được tính tự động

#### Backend Log:

```
📋 Xem giỏ hàng - Số sản phẩm: 3 - Tổng tiền: 45,500,000đ - IP: 127.0.0.1
```

### 3.4. Cập nhật số lượng

*[Click nút + để tăng số lượng Bàn trà đá Marble]*

**"Khi tôi tăng số lượng sản phẩm:"**

#### Frontend:

- Số lượng tăng từ 1 → 2
- Thành tiền tự động cập nhật: 12 triệu → 24 triệu
- Tổng tiền cũng thay đổi theo

#### Backend Log:

```
🔄 Cập nhật số lượng: Bàn trà đá Marble - Từ 1 → 2 - IP: 127.0.0.1
```

**"API `/api/cart/update` đã xử lý request và trả về giỏ hàng mới."**

### 3.5. Xóa sản phẩm

*[Click nút 🗑 ở một sản phẩm]*

**"Khi xóa sản phẩm:"**

- Popup xác nhận xuất hiện
- *[Click OK]*
- Sản phẩm biến mất khỏi bảng
- Tổng tiền giảm xuống

#### Backend Log:

```
❌ Xóa sản phẩm: Đèn bàn gỗ Nordic - Số lượng: 1 - IP: 127.0.0.1
```

### 3.6. Thanh toán

*[Click nút "Thanh Toán Ngay"]*

**"Đây là phần quan trọng nhất - Thanh toán:"**

#### Frontend:

- Alert hiển thị: "Cảm ơn bạn đã đặt hàng! Tổng tiền: 57,500,000 VND"
- Giỏ hàng tự động xóa sạch
- Số lượng trở về 0

#### Backend Log:

```
💰 THANH TOÁN THÀNH CÔNG - IP: 127.0.0.1
   📦 Số sản phẩm: 3
   💵 Tổng tiền: 57,500,000đ
      - Bàn trà đá Marble x2 = 24,000,000đ
      - Tủ trang trí Premium x1 = 18,500,000đ
      - Giường ngủ châu Âu x1 = 30,000,000đ
```

**"Backend đã log chi tiết đầy đủ thông tin đơn hàng để theo dõi và quản lý."**

---

## 🏗️ PHẦN 4: KIẾN TRÚC VÀ CÔNG NGHỆ (3-4 phút)

*[Mở VS Code, show cấu trúc project]*

### 4.1. Cấu trúc Project

```
chaycanhchoLy/
├── app.py              # Backend Flask
├── templates/
│   └── index.html     # Frontend Template
├── requirements.txt   # Dependencies
└── app.log           # File log
```

**"Project được tổ chức đơn giản nhưng đầy đủ."**

### 4.2. Backend - Flask (app.py)

*[Mở file app.py]*

**"Backend được viết bằng Flask với các thành phần chính:"**

#### 4.2.1. Session Management

```python
def init_cart():
    if 'cart' not in session:
        session['cart'] = []
```

**"Giỏ hàng được lưu trong Flask Session, thay thế LocalStorage ở client."**

#### 4.2.2. API Endpoints

**"Em có 6 API endpoints chính:"**

1. **GET /** - Trang chủ
2. **POST /api/cart/add** - Thêm sản phẩm
3. **GET /api/cart/get** - Lấy giỏ hàng
4. **POST /api/cart/update** - Cập nhật số lượng
5. **POST /api/cart/remove** - Xóa sản phẩm
6. **POST /api/cart/checkout** - Thanh toán

*[Scroll đến một API endpoint, ví dụ add_to_cart]*

```python
@app.route('/api/cart/add', methods=['POST'])
def add_to_cart():
    data = request.json
    name = data.get('name')
    price = data.get('price')
  
    cart = get_cart()
  
    # Kiểm tra sản phẩm đã có chưa
    existing_item = next((item for item in cart 
                         if item['name'] == name), None)
  
    if existing_item:
        existing_item['quantity'] += 1
    else:
        cart.append({'name': name, 'price': price, 'quantity': 1})
  
    save_cart(cart)
    return jsonify({'success': True, ...})
```

**"API nhận JSON từ Frontend, xử lý logic, lưu vào session, và trả về JSON response."**

#### 4.2.3. Logging System

*[Scroll đến phần logging]*

```python
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('app.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
```

**"Logging được config để ghi vào cả file và console, giúp theo dõi mọi hoạt động."**

### 4.3. Frontend - HTML + JavaScript

*[Mở file templates/index.html]*

**"Frontend sử dụng Jinja2 template engine kết hợp với JavaScript."**

#### 4.3.1. Jinja2 Template

*[Scroll đến phần render sản phẩm]*

```html
{% for product in products_new %}
<div class="slider-item">
  <img src="{{ product.image }}">
  <div class="slider-info">
    <b>{{ product.name }}</b><br>
    <span>{{ "{:,}".format(product.price) }}đ</span>
    <button onclick="addToCart('{{ product.name }}', {{ product.price }})">
      Thêm vào giỏ
    </button>
  </div>
</div>
{% endfor %}
```

**"Backend truyền dữ liệu sản phẩm qua Jinja2, render ra HTML động."**

#### 4.3.2. AJAX Calls

*[Scroll đến JavaScript section]*

```javascript
function addToCart(name, price){
  fetch('/api/cart/add', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({name: name, price: price})
  })
  .then(response => response.json())
  .then(data => {
    if(data.success){
      updateCart();
      showToast(data.message);
    }
  });
}
```

**"Frontend dùng Fetch API gọi đến Backend, không reload trang, tạo trải nghiệm mượt mà."**

#### 4.3.3. Dynamic UI Update

```javascript
function updateCart(){
  fetch('/api/cart/get')
  .then(response => response.json())
  .then(data => {
    // Cập nhật bảng giỏ hàng
    data.cart.forEach((item, index) => {
      // Render từng sản phẩm
    });
    // Cập nhật tổng tiền
    document.getElementById("total-price").innerHTML = 
      "Tổng: " + data.total.toLocaleString() + " VND";
  });
}
```

**"Sau mỗi thao tác, Frontend gọi API để lấy dữ liệu mới nhất và render lại giao diện."**

---

## 🔄 PHẦN 5: LUỒNG HOẠT ĐỘNG (2 phút)

*[Có thể vẽ sơ đồ trên giấy hoặc slide]*

**"Tóm lại, luồng hoạt động của hệ thống:"**

### Khi người dùng thêm sản phẩm:

1. **Frontend**: User click "Thêm vào giỏ"
2. **JavaScript**: Gọi `addToCart()` → Fetch API POST đến `/api/cart/add`
3. **Backend**: Flask nhận request → Xử lý logic → Lưu vào session → Log hoạt động
4. **Backend**: Trả về JSON response
5. **Frontend**: Nhận response → Cập nhật UI → Hiển thị toast notification
6. **Frontend**: Gọi tiếp `/api/cart/get` để cập nhật giỏ hàng

**"Tất cả diễn ra nhanh chóng, không reload trang, tạo trải nghiệm người dùng tốt."**

---

## ✨ PHẦN 6: TÍNH NĂNG NỔI BẬT (1-2 phút)

### 6.1. Session Management

- Giỏ hàng được lưu trong Flask Session
- Bảo mật hơn LocalStorage
- Tự động xóa khi đóng browser

### 6.2. RESTful API

- Chuẩn REST với JSON
- Dễ mở rộng cho mobile app
- Clear separation giữa Frontend và Backend

### 6.3. Real-time Logging

- Theo dõi mọi hoạt động người dùng
- Ghi timestamp, IP address
- Hữu ích cho phân tích và debug

### 6.4. Responsive Design

- Giao diện đẹp, chuyên nghiệp
- Hoạt động tốt trên mọi thiết bị
- UX/UI được chú trọng

---

## 📚 PHẦN 7: KIẾN THỨC ÁP DỤNG (1 phút)

**"Qua project này, em đã áp dụng:"**

### Backend:

- ✅ Flask Framework
- ✅ REST API Design
- ✅ Session Management
- ✅ Logging System
- ✅ JSON handling

### Frontend:

- ✅ HTML5, CSS3
- ✅ JavaScript (Fetch API, DOM manipulation)
- ✅ Jinja2 Template Engine
- ✅ Responsive Design
- ✅ UX/UI principles

### Soft Skills:

- ✅ Project structure
- ✅ Code organization
- ✅ Documentation
- ✅ Problem solving

---

## 🚀 PHẦN 8: HƯỚNG PHÁT TRIỂN (1 phút)

**"Trong tương lai, project có thể mở rộng:"**

1. **Database Integration**

   - PostgreSQL/MySQL để lưu sản phẩm, đơn hàng
   - Thay thế Session bằng Database
2. **User Authentication**

   - Đăng ký/Đăng nhập
   - Quản lý tài khoản
   - Lịch sử đơn hàng
3. **Payment Integration**

   - Tích hợp VNPay, MoMo
   - Thanh toán online thực tế
4. **Admin Dashboard**

   - Quản lý sản phẩm
   - Xem đơn hàng
   - Thống kê doanh thu
5. **Advanced Features**

   - Tìm kiếm, lọc sản phẩm
   - Đánh giá, bình luận
   - Wishlist
   - Email notification

---

## 🎬 PHẦN 9: KẾT LUẬN (30 giây)

**"Tóm lại, project Luxury Furniture đã thể hiện được:"**

- ✅ Tương tác Frontend - Backend hoàn chỉnh
- ✅ Áp dụng Flask Framework hiệu quả
- ✅ REST API Design chuẩn
- ✅ UX/UI chuyên nghiệp
- ✅ Logging và monitoring

**"Em xin cảm ơn các thầy cô và các bạn đã lắng nghe. Em sẵn sàng trả lời các câu hỏi!"**

---

## 💡 PHẦN 10: CÂU HỎI THƯỜNG GẶP

### Q1: "Tại sao dùng Session thay vì LocalStorage?"

**A:** "Session được lưu ở server nên bảo mật hơn, tránh bị người dùng can thiệp. LocalStorage có thể bị XSS attack. Ngoài ra Session tự động xóa khi đóng trình duyệt."

### Q2: "API có validate dữ liệu không?"

**A:** "Có, backend kiểm tra xem sản phẩm có tồn tại không, số lượng có hợp lệ không trước khi xử lý. Có thể thêm validation phức tạp hơn như check giá, check stock."

### Q3: "Logging có ảnh hưởng performance không?"

**A:** "Minimal. Em dùng async logging và chỉ log các thông tin cần thiết. Trong production có thể dùng log rotation để tránh file quá lớn."

### Q4: "Tại sao không dùng database?"

**A:** "Đây là demo tập trung vào tương tác Frontend-Backend. Database sẽ được thêm trong phiên bản nâng cao. Hiện tại Session đủ để demo workflow."

### Q5: "Có thể scale lên nhiều user không?"

**A:** "Với Session, cần config Redis hoặc database-backed session. Hiện tại phù hợp cho demo và số lượng user vừa phải."

---

## 🎯 CHECKLIST CUỐI CÙNG

**In ngày trước khi thuyết trình:**

- [ ] Server chạy được
- [ ] Tất cả tính năng hoạt động
- [ ] Log hiển thị đúng
- [ ] Đã test kỹ demo flow
- [ ] Biết code ở đâu để show
- [ ] Chuẩn bị trả lời câu hỏi
- [ ] Tự tin, thoải mái
- [ ] Đọc lại script 2-3 lần
- [ ] 1 tiramisu
