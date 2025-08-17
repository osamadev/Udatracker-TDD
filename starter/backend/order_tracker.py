# This module contains the OrderTracker class, which encapsulates the core
# business logic for managing orders.

class OrderTracker:
    """
    Manages customer orders, providing functionalities to add, update,
    and retrieve order information.
    """
    def __init__(self, storage):
        required_methods = ['save_order', 'get_order', 'get_all_orders']
        for method in required_methods:
            if not hasattr(storage, method) or not callable(getattr(storage, method)):
                raise TypeError(f"Storage object must implement a callable '{method}' method.")
        self.storage = storage

    def add_order(self, order_id: str, item_name: str, quantity: int, customer_id: str, status: str = "pending"):
        """
        Adds a new order
        """
        self.storage.save_order(order_id, {
            "item_name": item_name,
            "quantity": quantity,
            "customer_id": customer_id,
            "status": status
        })
        return {"order_id": order_id}

    def get_order_by_id(self, order_id: str):
        """
        Returns the order with the given order_id.
        """
        order = self.storage.get_order(order_id)
        if order:
            return {"order_id": order_id, **order}
        return None

    def update_order_status(self, order_id: str, new_status: str):
        """
        Updates the status of an order.
        """
        order = self.storage.get_order(order_id)
        if not order:
            return False
        order["status"] = new_status
        self.storage.save_order(order_id, order)
        return True

    def list_all_orders(self):
        """
        Returns a list of all orders.
        """
        orders_dict = self.storage.get_all_orders()
        return [{"order_id": order_id, **order_data} for order_id, order_data in orders_dict.items()]

    def list_orders_by_status(self, status: str):
        """
        Returns a list of all orders with the given status.
        """
        orders_dict = self.storage.get_all_orders()
        return [{"order_id": order_id, **order_data} for order_id, order_data in orders_dict.items() if order_data.get("status") == status]