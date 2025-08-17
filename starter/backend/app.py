from flask import Flask, request, jsonify, send_from_directory
from order_tracker import OrderTracker
from in_memory_storage import InMemoryStorage

app = Flask(__name__, static_folder='../frontend')
in_memory_storage = InMemoryStorage()
order_tracker = OrderTracker(in_memory_storage)

@app.route('/')
def serve_index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/<path:filename>')
def serve_static(filename):
    return send_from_directory(app.static_folder, filename)

@app.route('/api/orders', methods=['POST'])
def add_order_api():
    data = request.get_json()
    order_id = data.get('order_id')
    item_name = data.get('item_name')
    quantity = data.get('quantity')
    customer_id = data.get('customer_id')
    status = data.get('status', 'pending')
    result = order_tracker.add_order(order_id, item_name, quantity, customer_id, status)
    return jsonify(result), 201

@app.route('/api/orders/<string:order_id>', methods=['GET'])
def get_order_api(order_id):
    order = order_tracker.get_order_by_id(order_id)
    if order is None:
        return jsonify({"error": "Order not found"}), 404
    return jsonify(order)

@app.route('/api/orders/<string:order_id>/status', methods=['PUT'])
def update_order_status_api(order_id):
    data = request.get_json()
    new_status = data.get('new_status')
    result = order_tracker.update_order_status(order_id, new_status)
    if result:
        # Get the updated order to return the new status
        updated_order = order_tracker.get_order_by_id(order_id)
        return jsonify({"status": new_status})
    else:
        return jsonify({"error": "Order not found"}), 404

@app.route('/api/orders', methods=['GET'])
def list_orders_api():
    status = request.args.get('status')
    if status:
        return jsonify(order_tracker.list_orders_by_status(status))
    else:
        return jsonify(order_tracker.list_all_orders())

if __name__ == '__main__':
    app.run(debug=True)