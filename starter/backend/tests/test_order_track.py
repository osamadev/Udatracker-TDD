import pytest
from unittest.mock import Mock
import sys
import os

# Adding the parent directory to the path so we can import the modules
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from order_tracker import OrderTracker

# --- Fixtures for Unit Tests ---

@pytest.fixture
def mock_storage():
    """
    Provides a mock storage object for tests.
    This mock will be configured to simulate various storage behaviors.
    """
    mock = Mock()
    # By default, mock get_order to return None (no order found)
    mock.get_order.return_value = None
    # By default, mock get_all_orders to return an empty dict
    mock.get_all_orders.return_value = {}
    return mock

@pytest.fixture
def order_tracker(mock_storage):
    """
    Provides an OrderTracker instance initialized with the mock_storage.
    """
    return OrderTracker(mock_storage)

#
# --- The student will add test functions below this line during the codelab ---
#

def test_add_order_successfully(order_tracker, mock_storage):
    """
    Test that a new order can be added successfully.
    """
    # Arrange
    order_id = "ORD001"
    item_name = "Laptop"
    quantity = 2
    customer_id = "CUST123"
    status = "pending"
    
    # Act
    result = order_tracker.add_order(order_id, item_name, quantity, customer_id, status)
    
    # Assert
    assert result == {"order_id": order_id}
    mock_storage.save_order.assert_called_once_with(order_id, {
        "item_name": item_name,
        "quantity": quantity,
        "customer_id": customer_id,
        "status": status
    })

def test_add_order_with_default_status(order_tracker, mock_storage):
    """
    Test that a new order can be added with default status when not specified.
    """
    # Arrange
    order_id = "ORD002"
    item_name = "Mouse"
    quantity = 5
    customer_id = "CUST456"
    
    # Act
    result = order_tracker.add_order(order_id, item_name, quantity, customer_id)
    
    # Assert
    assert result == {"order_id": order_id}
    mock_storage.save_order.assert_called_once_with(order_id, {
        "item_name": item_name,
        "quantity": quantity,
        "customer_id": customer_id,
        "status": "pending"  # Default status
    })

def test_add_order_stores_correct_details(order_tracker, mock_storage):
    """
    Test that all order details (ID, items, customer) are stored correctly.
    """
    # Arrange
    order_id = "ORD003"
    item_name = "Keyboard"
    quantity = 1
    customer_id = "CUST789"
    status = "confirmed"
    
    # Act
    order_tracker.add_order(order_id, item_name, quantity, customer_id, status)
    
    # Assert - Verify the exact data structure that was saved
    expected_order_data = {
        "item_name": item_name,
        "quantity": quantity,
        "customer_id": customer_id,
        "status": status
    }
    
    # Check that save_order was called with correct parameters
    mock_storage.save_order.assert_called_once_with(order_id, expected_order_data)
    
    # Verify the call arguments in detail
    call_args = mock_storage.save_order.call_args
    assert call_args[0][0] == order_id  # First argument should be order_id
    assert call_args[0][1] == expected_order_data  # Second argument should be order data


def test_get_order_by_id_returns_correct_order(order_tracker, mock_storage):
    """
    Test that get_order_by_id returns the correct order.
    """
    # Arrange
    order_id = "ORD004"
    item_name = "Monitor"
    quantity = 3
    customer_id = "CUST101"
    status = "confirmed"
    mock_storage.get_order.return_value = {
        "item_name": item_name,
        "quantity": quantity,
        "customer_id": customer_id,
        "status": status
    }
    
    # Act
    result = order_tracker.get_order_by_id(order_id)

    # Assert
    assert result == {"order_id": order_id, "item_name": item_name, "quantity": quantity, "customer_id": customer_id, "status": status}
    mock_storage.get_order.assert_called_once_with(order_id)

def test_update_order_status_updates_status(order_tracker, mock_storage):
    """
    Test that update_order_status updates the status of an order.
    """
    # Arrange
    order_id = "ORD005"
    new_status = "shipped"
    mock_storage.get_order.return_value = {
        "item_name": "Monitor",
        "quantity": 3,
        "customer_id": "CUST101",
        "status": "confirmed"
    }

    # Act
    result = order_tracker.update_order_status(order_id, new_status)
    
    # Assert
    assert result == True
    mock_storage.save_order.assert_called_once_with(order_id, {
        "item_name": "Monitor",
        "quantity": 3,
        "customer_id": "CUST101",
        "status": new_status
    })


def test_list_orders_by_status_returns_correct_orders(order_tracker, mock_storage):
    """
    Test that list_orders_by_status returns the correct orders.
    """
    # Arrange
    status = "confirmed"
    mock_storage.get_all_orders.return_value = {
        "ORD006": {
            "item_name": "Monitor",
            "quantity": 3,
            "customer_id": "CUST101",
            "status": status
        },
        "ORD007": {
            "item_name": "Keyboard",
            "quantity": 1,
            "customer_id": "CUST102",
            "status": "pending"
        }
    }
    
    # Act
    result = order_tracker.list_orders_by_status(status)
    
    # Assert
    assert result == [
        {"order_id": "ORD006", "item_name": "Monitor", "quantity": 3, "customer_id": "CUST101", "status": status}
    ]
    mock_storage.get_all_orders.assert_called_once()

def test_list_all_orders_returns_all_orders(order_tracker, mock_storage):
    """
    Test that list_all_orders returns all orders.
    """
    # Arrange
    mock_storage.get_all_orders.return_value = {
        "ORD008": {
            "item_name": "Monitor",
            "quantity": 3,
            "customer_id": "CUST101",
            "status": "confirmed"
        },
        "ORD009": {
            "item_name": "Keyboard",
            "quantity": 1,
            "customer_id": "CUST102",
            "status": "pending"
        }
    }
    
    # Act
    result = order_tracker.list_all_orders()
    
    # Assert
    assert result == [
        {"order_id": "ORD008", "item_name": "Monitor", "quantity": 3, "customer_id": "CUST101", "status": "confirmed"},
        {"order_id": "ORD009", "item_name": "Keyboard", "quantity": 1, "customer_id": "CUST102", "status": "pending"}
    ]
    mock_storage.get_all_orders.assert_called_once()


