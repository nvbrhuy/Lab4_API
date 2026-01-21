from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)

# Đường dẫn file JSON
DATA_DIR = "/app/data"
DATA_FILE = os.path.join(DATA_DIR, "orders.json")

# Đảm bảo thư mục và file tồn tại
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w") as f:
        json.dump([], f)


def read_orders():
    """Đọc danh sách đơn hàng từ file JSON"""
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def write_orders(orders):
    """Ghi danh sách đơn hàng vào file JSON"""
    with open(DATA_FILE, "w") as f:
        json.dump(orders, f, indent=4)


@app.route('/orders', methods=['POST'])
def create_order():
    # 1. Nhận dữ liệu JSON từ Client gửi lên
    data = request.get_json()

    # 2. Validate đơn giản
    if not data or 'product' not in data or 'amount' not in data:
        return jsonify({"error": "Invalid Data"}), 400

    # 3. Đọc dữ liệu hiện có
    orders = read_orders()

    # 4. Tạo đơn hàng mới
    new_order = {
        "id": len(orders) + 1,
        "product": data['product'],
        "amount": data['amount'],
        "status": "CONFIRMED"
    }

    # 5. Ghi vào file JSON
    orders.append(new_order)
    write_orders(orders)

    print(f"Received Order: {new_order}")

    return jsonify(new_order), 201


@app.route('/orders', methods=['GET'])
def get_orders():
    orders = read_orders()
    return jsonify({
        "total": len(orders),
        "data": orders
    })


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
