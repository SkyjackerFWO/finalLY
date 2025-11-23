#!/bin/bash

# Script tự động setup và chạy Luxury Furniture Website
# Dành cho macOS và Linux

echo "🚀 Bắt đầu setup Luxury Furniture Website..."
echo ""

# Kiểm tra Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 chưa được cài đặt!"
    echo "Vui lòng cài đặt Python từ: https://www.python.org/downloads/"
    exit 1
fi

echo "✅ Đã tìm thấy Python: $(python3 --version)"
echo ""

# Tạo virtual environment
echo "📦 Tạo virtual environment..."
python3 -m venv venv

# Kích hoạt virtual environment
echo "🔧 Kích hoạt virtual environment..."
source venv/bin/activate

# Cài đặt dependencies
echo "📥 Cài đặt các package cần thiết..."
pip install --upgrade pip
pip install -r requirements.txt

echo ""
echo "✅ Setup hoàn tất!"
echo ""
echo "🎉 Khởi động server..."
echo "🌐 Website sẽ chạy tại: http://localhost:5000"
echo "⏹️  Nhấn Ctrl+C để dừng server"
echo ""

# Chạy Flask app
python3 app.py
