from flask import Flask, render_template, request, jsonify, session
import json
import os
import logging
from datetime import datetime

# Cấu hình logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('app.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.secret_key = 'luxury_furniture_secret_key_2024'

# Tắt log HTTP requests của Werkzeug
log = logging.getLogger('werkzeug')
log.setLevel(logging.ERROR)

# Dữ liệu sản phẩm
PRODUCTS_NEW = [
    {
        'id': 1,
        'name': 'Bàn trà đá Marble',
        'price': 12000000,
        'image': 'https://img5.su-cdn.com/cdn-cgi/image/width=600,height=600/mall/file/2021/10/09/35e8c5ec3280417eaeb2f8dad33e7662.jpg'
    },
    {
        'id': 2,
        'name': 'Đèn bàn gỗ Nordic',
        'price': 2300000,
        'image': 'https://image.made-in-china.com/2f0j00FyflzWvKnIgH/Children-Reading-Light-Bedroom-Bedside-Lamp-Table-Lamp-Nightstand-Lamp.jpg'
    },
    {
        'id': 3,
        'name': 'Tủ trang trí Premium',
        'price': 18500000,
        'image': 'https://decorrustic.com.vn/wp-content/uploads/2022/12/3-11.jpg'
    },
    {
        'id': 4,
        'name': 'Bàn ăn gỗ sồi',
        'price': 15000000,
        'image': 'https://image.made-in-china.com/2f0j00SnKVqfYGaQrl/European-Style-Log-Simple-Large-Area-Coffee-Table.webp'
    }
]

PRODUCTS_POPULAR = [
    {
        'id': 5,
        'name': 'Ghế Armchair sang trọng',
        'price': 8200000,
        'image': 'https://cgmood.com/storage/previews/04-2022/114181/114181-317738.jpg'
    },
    {
        'id': 6,
        'name': 'Bàn làm việc Classic',
        'price': 9800000,
        'image': 'https://alexnld.com/wp-content/uploads/2020/12/cc2252ea-1952-4071-b374-5e51376531ee-500x500.jpg'
    },
    {
        'id': 7,
        'name': 'Tủ sách Vintage',
        'price': 7500000,
        'image': 'https://noithatxuatnhapkhau.com/wp-content/uploads/2024/01/Tribesigns-72-inch-Tall-Large-Open-Bookcases-Wood-Display-Shelving-Unit-Kids-Bookcase-For-Study-Room.webp'
    },
    {
        'id': 8,
        'name': 'Giường ngủ châu Âu',
        'price': 30000000,
        'image': 'https://th.bing.com/th/id/R.f2fdfee4c5ca48bf53cd58df638c190f?rik=3%2fFiQAo2%2b01b7w&riu=http%3a%2f%2fcanihome.vn%2fwp-content%2fuploads%2f2024%2f03%2fgiuong-ngu-chau-au4.jpg&ehk=OxqgaonHA5DJvO%2b1HIpLNLjDAiVpPsB9z%2fefOYsaFKo%3d&risl=&pid=ImgRaw&r=0'
    }
]

PRODUCTS_FEATURED = [
    {
        'id': 9,
        'name': 'Sofa da Ý cao cấp',
        'price': 25000000,
        'image': 'https://media.karousell.com/media/photos/products/2024/7/5/dusten_modern_genuine_leather__1720193907_bd0f9ade.jpg',
        'description': 'Da cao cấp nhập khẩu Ý.'
    },
    {
        'id': 10,
        'name': 'Bàn ăn gỗ sồi',
        'price': 15000000,
        'image': 'https://res.litfad.com/site/img/item/2024/08/07/13631286/584x584.jpg',
        'description': 'Phong cách Bắc Âu sang trọng, bền bỉ.'
    },
    {
        'id': 11,
        'name': 'Giường ngủ châu Âu',
        'price': 30000000,
        'image': 'https://assets.wfcdn.com/im/97950228/resize-h600-w600%5Ecompr-r85/2662/266236105/Cannyn+Upholstered+Storage+Bed.jpg',
        'description': 'Form dáng mềm mại & cực kỳ chắc chắn.'
    }
]

ROOMS = [
    {'name': 'Phòng khách', 'image': 'https://as1.ftcdn.net/jpg/10/64/66/32/1000_F_1064663294_3He9x6ePNlAQEJouQZoJjdhdUDmXArwd.jpg'},
    {'name': 'Phòng ngủ', 'image': 'https://flexfit.vn/wp-content/uploads/2020/09/ph%C3%B2ng-ng%E1%BB%A7-4.jpg'},
    {'name': 'Phòng ăn', 'image': 'https://xaynhasaigon.vn/wp-content/uploads/2018/08/A-Vinh-bep-an-v-1.jpg'},
    {'name': 'Phòng làm việc', 'image': 'https://www.closetsbydesign.com/wp-content/uploads/2018/10/CBD-Home-office_V3_03-1024x1024.jpg'}
]


def init_cart():
    """Khởi tạo giỏ hàng trong session"""
    if 'cart' not in session:
        session['cart'] = []


def get_cart():
    """Lấy giỏ hàng từ session"""
    return session.get('cart', [])


def save_cart(cart):
    """Lưu giỏ hàng vào session"""
    session['cart'] = cart


@app.route('/')
def index():
    """Trang chủ"""
    init_cart()
    logger.info(f" Người dùng truy cập trang chủ - IP: {request.remote_addr}")
    return render_template('index.html',
                         products_new=PRODUCTS_NEW,
                         products_popular=PRODUCTS_POPULAR,
                         products_featured=PRODUCTS_FEATURED,
                         rooms=ROOMS,
                         cart_count=sum(item['quantity'] for item in get_cart()))


@app.route('/api/cart/add', methods=['POST'])
def add_to_cart():
    """Thêm sản phẩm vào giỏ hàng"""
    data = request.json
    name = data.get('name')
    price = data.get('price')
    
    cart = get_cart()
    
    # Kiểm tra xem sản phẩm đã có trong giỏ chưa
    existing_item = next((item for item in cart if item['name'] == name), None)
    
    if existing_item:
        existing_item['quantity'] += 1
        logger.info(f" Tăng số lượng sản phẩm: {name} - Số lượng mới: {existing_item['quantity']} - IP: {request.remote_addr}")
    else:
        cart.append({
            'name': name,
            'price': price,
            'quantity': 1
        })
        logger.info(f"+ Thêm sản phẩm mới vào giỏ: {name} - Giá: {price:,}đ - IP: {request.remote_addr}")
    
    save_cart(cart)
    
    return jsonify({
        'success': True,
        'message': f'Đã thêm {name} vào giỏ!',
        'cart_count': sum(item['quantity'] for item in cart)
    })


@app.route('/api/cart/get', methods=['GET'])
def get_cart_api():
    """Lấy thông tin giỏ hàng"""
    cart = get_cart()
    total = sum(item['price'] * item['quantity'] for item in cart)
    
    logger.info(f" Xem giỏ hàng - Số sản phẩm: {len(cart)} - Tổng tiền: {total:,}đ - IP: {request.remote_addr}")
    
    return jsonify({
        'cart': cart,
        'total': total,
        'cart_count': sum(item['quantity'] for item in cart)
    })


@app.route('/api/cart/update', methods=['POST'])
def update_cart():
    """Cập nhật số lượng sản phẩm trong giỏ"""
    data = request.json
    index = data.get('index')
    amount = data.get('amount')
    
    cart = get_cart()
    
    if 0 <= index < len(cart):
        product_name = cart[index]['name']
        old_quantity = cart[index]['quantity']
        cart[index]['quantity'] += amount
        
        if cart[index]['quantity'] <= 0:
            cart.pop(index)
            logger.info(f" Xóa sản phẩm do số lượng = 0: {product_name} - IP: {request.remote_addr}")
        else:
            logger.info(f" Cập nhật số lượng: {product_name} - Từ {old_quantity} → {cart[index]['quantity']} - IP: {request.remote_addr}")
        
        save_cart(cart)
        
        total = sum(item['price'] * item['quantity'] for item in cart)
        
        return jsonify({
            'success': True,
            'cart': cart,
            'total': total,
            'cart_count': sum(item['quantity'] for item in cart)
        })
    
    logger.warning(f"⚠️ Cố gắng cập nhật sản phẩm không tồn tại - Index: {index} - IP: {request.remote_addr}")
    return jsonify({'success': False, 'message': 'Sản phẩm không tồn tại'})


@app.route('/api/cart/remove', methods=['POST'])
def remove_from_cart():
    """Xóa sản phẩm khỏi giỏ hàng"""
    data = request.json
    index = data.get('index')
    
    cart = get_cart()
    
    if 0 <= index < len(cart):
        removed_product = cart[index]
        cart.pop(index)
        save_cart(cart)
        
        logger.info(f"❌ Xóa sản phẩm: {removed_product['name']} - Số lượng: {removed_product['quantity']} - IP: {request.remote_addr}")
        
        total = sum(item['price'] * item['quantity'] for item in cart)
        
        return jsonify({
            'success': True,
            'cart': cart,
            'total': total,
            'cart_count': sum(item['quantity'] for item in cart)
        })
    
    logger.warning(f"⚠️ Cố gắng xóa sản phẩm không tồn tại - Index: {index} - IP: {request.remote_addr}")
    return jsonify({'success': False, 'message': 'Sản phẩm không tồn tại'})


@app.route('/api/cart/checkout', methods=['POST'])
def checkout():
    """Thanh toán"""
    cart = get_cart()
    
    if not cart:
        # logger.warning(f"⚠️ Thử thanh toán giỏ hàng trống - IP: {request.remote_addr}")
        return jsonify({'success': False, 'message': 'Giỏ hàng đang trống!'})
    
    total = sum(item['price'] * item['quantity'] for item in cart)
    
    # Log chi tiết đơn hàng
    logger.info(f"💰 THANH TOÁN THÀNH CÔNG - IP: {request.remote_addr}")
    logger.info(f"   📦 Số sản phẩm: {len(cart)}")
    logger.info(f"   💵 Tổng tiền: {total:,}đ")
    for item in cart:
        logger.info(f"      - {item['name']} x{item['quantity']} = {item['price'] * item['quantity']:,}đ")
    
    # Lưu đơn hàng vào file (hoặc database)
    order = {
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'ip': request.remote_addr,
        'items': cart,
        'total': total
    }
    
    # Xóa giỏ hàng sau khi thanh toán
    save_cart([])
    
    return jsonify({
        'success': True,
        'message': f'Cảm ơn bạn đã đặt hàng! Tổng tiền: {total:,} VND',
        'total': total
    })


@app.route('/api/contact', methods=['POST'])
def contact():
    """Xử lý form liên hệ"""
    data = request.json
    name = data.get('name')
    email = data.get('email')
    message = data.get('message')
    
    logger.info(f"📧 Nhận form liên hệ mới - IP: {request.remote_addr}")
    logger.info(f"   👤 Tên: {name}")
    logger.info(f"   📬 Email: {email}")
    logger.info(f"   💬 Nội dung: {message[:50]}..." if len(message) > 50 else f"   💬 Nội dung: {message}")
    
    # Lưu thông tin liên hệ vào file hoặc gửi email
    contact_info = {
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'ip': request.remote_addr,
        'name': name,
        'email': email,
        'message': message
    }
    
    # Lưu vào file JSON
    contacts_file = 'contacts.json'
    contacts = []
    
    if os.path.exists(contacts_file):
        with open(contacts_file, 'r', encoding='utf-8') as f:
            contacts = json.load(f)
    
    contacts.append(contact_info)
    
    with open(contacts_file, 'w', encoding='utf-8') as f:
        json.dump(contacts, f, ensure_ascii=False, indent=2)
    
    return jsonify({
        'success': True,
        'message': 'Cảm ơn bạn đã liên hệ! Chúng tôi sẽ phản hồi sớm nhất.'
    })


if __name__ == '__main__':
    logger.info("🚀 Khởi động server Luxury Furniture...")
    logger.info("📍 Server đang chạy tại: http://localhost:5000")
    app.run(debug=False, host='0.0.0.0', port=5000)
