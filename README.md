## Project Implementation Notes

### Changes Made During Development

#### 1. **CRUD Operations in Order Tracker class & API operations in Flask App**
- **Create**: Implemented `add_order()` method to create new orders with validation
- **Read**: Implemented `get_order_by_id()` and `list_all_orders()` methods for data retrieval
- **Update**: Implemented `update_order_status()` method to modify order status
- **Delete**: Orders are managed through status updates (soft delete approach)
- **API Endpoints**: All CRUD operations exposed through RESTful API endpoints:
  - `POST /api/orders` - Create new order
  - `GET /api/orders` - List all orders
  - `GET /api/orders/<id>` - Get specific order
  - `PUT /api/orders/<id>/status` - Update order status
  - `GET /api/orders?status=<status>` - Filter orders by status

#### 2. **Data Structure Improvements**
- **Issue**: The original `InMemoryStorage.get_all_orders()` returned a dictionary, but the frontend expected an array format
- **Solution**: Modified `OrderTracker.list_all_orders()` and `list_orders_by_status()` to return arrays with `order_id` included in each order object
- **Impact**: Fixed "orders.forEach is not a function" error and "Order undefined added" message

#### 3. **API Response Format Standardization**
- **Issue**: API endpoints returned inconsistent response formats (booleans vs objects, missing order_id)
- **Solution**: Standardized all API responses to include proper JSON objects with consistent structure
- **Changes**:
  - `add_order()` returns `{"order_id": order_id}`
  - `get_order_by_id()` includes `order_id` in the returned object
  - `update_order_status()` returns `{"status": new_status}` instead of boolean

#### 4. **HTTP Status Code Corrections**
- **Issue**: API tests expected specific HTTP status codes that weren't implemented
- **Solution**: Updated API endpoints to return appropriate status codes:
  - POST `/api/orders` returns 201 (Created)
  - GET `/api/orders/<id>` returns 404 for non-existent orders
  - PUT `/api/orders/<id>/status` returns 404 for non-existent orders

#### 5. **Test Infrastructure Fixes**
- **Issue**: Import errors when running tests due to relative import structure
- **Solution**: Fixed import paths in test files by adding proper path manipulation:
  ```python
  import sys
  import os
  sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
  ```

### Challenges Faced

#### 1. **Import Path Resolution**
- **Challenge**: Tests couldn't import modules due to relative import issues
- **Resolution**: Implemented absolute imports with path manipulation for test files

#### 2. **Data Format Mismatch**
- **Challenge**: Frontend expected array format but backend returned dictionary format
- **Resolution**: Refactored data structures to maintain consistency across frontend and backend

#### 3. **API Contract Alignment**
- **Challenge**: Tests expected specific response formats that didn't match implementation
- **Resolution**: Aligned API responses with test expectations while maintaining functionality


### Final Test Results
- **Unit Tests**: 7 tests passing (OrderTracker functionality)
- **API Tests**: 6 tests passing (Flask API endpoints)
- **Total**: 13 tests passing with comprehensive coverage

---

## Technical Architecture

### System Components

#### 1. **OrderTracker Class** (`order_tracker.py`)
- **Purpose**: Core business logic for order management
- **Responsibilities**:
  - Order creation with validation
  - Order retrieval and filtering
  - Status updates and management
  - Data transformation for API responses

#### 2. **InMemoryStorage Class** (`in_memory_storage.py`)
- **Purpose**: Data persistence layer (in-memory)
- **Responsibilities**:
  - Order data storage and retrieval
  - Data copying for immutability
  - Storage cleanup and management

#### 3. **Flask API Layer** (`app.py`)
- **Purpose**: RESTful API interface
- **Responsibilities**:
  - HTTP request handling
  - JSON serialization/deserialization
  - Status code management
  - Static file serving for frontend

#### 4. **Frontend Interface** (`frontend/`)
- **Purpose**: User interface for order management
- **Features**:
  - Order creation form
  - Order listing and filtering
  - Status updates
  - Real-time data display

### Data Flow Architecture

```
Frontend (HTML/JS) 
    ↓ HTTP Requests
Flask API (app.py)
    ↓ Method Calls
OrderTracker (order_tracker.py)
    ↓ Storage Operations
InMemoryStorage (in_memory_storage.py)
```

---

## API Documentation

### Endpoints Overview

| Method | Endpoint | Description | Status Code |
|--------|----------|-------------|-------------|
| POST | `/api/orders` | Create new order | 201 |
| GET | `/api/orders` | List all orders | 200 |
| GET | `/api/orders?status=<status>` | Filter orders by status | 200 |
| GET | `/api/orders/<order_id>` | Get specific order | 200/404 |
| PUT | `/api/orders/<order_id>/status` | Update order status | 200/404 |

### Request/Response Examples

#### Create Order
```bash
POST /api/orders
Content-Type: application/json

{
  "order_id": "ORD001",
  "item_name": "Laptop",
  "quantity": 2,
  "customer_id": "CUST123",
  "status": "pending"
}
```

**Response (201):**
```json
{
  "order_id": "ORD001"
}
```

#### Get Order
```bash
GET /api/orders/ORD001
```

**Response (200):**
```json
{
  "order_id": "ORD001",
  "item_name": "Laptop",
  "quantity": 2,
  "customer_id": "CUST123",
  "status": "pending"
}
```

---

## Testing Strategy

### Test Coverage

#### Unit Tests (`test_order_track.py`)
- **Order Creation**: Validates order addition with proper data storage
- **Order Retrieval**: Tests order lookup by ID
- **Status Updates**: Verifies order status modification
- **Data Filtering**: Tests order listing by status

#### Integration Tests (`test_api.py`)
- **API Endpoints**: Tests all REST endpoints
- **HTTP Status Codes**: Validates proper status code responses
- **JSON Serialization**: Ensures proper data format
- **Error Scenarios**: Tests 404 responses for missing resources

### Test Execution
```bash
# Run all tests
python -m pytest tests/ -v

# Run specific test file
python -m pytest tests/test_order_track.py -v
python -m pytest tests/test_api.py -v
```
---

## Development Workflow

### TDD Implementation Steps

1. **Write Failing Test** (Red)
   - Define expected behavior
   - Ensure test fails initially

   ```python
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
   ```

   ```python
   def add_order(self, order_id: str, item_name: str, quantity: int, customer_id: str, status: str = "pending"):
        pass
   ```

    #### Screenshot for failing test - Red

   ![Alt text](/starter/TDD_cycle_images/01_Failing_Test.png "Writing failing test - Red")

2. **Implement Minimum Code** (Green)
   - Write code to make test pass
   - Keep implementation simple

   ```python
   def add_order(self, order_id: str, item_name: str, quantity: int, customer_id: str, status: str = "pending"):
        #add minimum code to make the test pass
        self.storage.save_order(order_id, {
            "item_name": item_name,
            "quantity": quantity,
            "customer_id": customer_id,
            "status": status
        })
        return {"order_id": order_id}
   ```
   
   #### Screenshot for minimum code to pass - Green

   ![Alt text](/starter/TDD_cycle_images/02_Pass_Scenario_Green.png "Minimum Code to pass - Green")

3. **Refactor** (Refactor)
   - Improve code quality
   - Maintain test coverage

   ```python
   def add_order_api():
    data = request.get_json()
    order_id = data.get('order_id')
    item_name = data.get('item_name')
    quantity = data.get('quantity')
    customer_id = data.get('customer_id')
    status = data.get('status', 'pending')
    result = order_tracker.add_order(order_id, item_name, quantity, customer_id, status)
    return jsonify(result), 201
   ```

   ```python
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
   ```

    #### Screenshot for all unit tests pass after refactoring

    ![Alt text](/starter/TDD_cycle_images/03_Refactor_step.png "Refactoring")


    #### Screenshot for all tests (unit test + integration) pass after refactoring

    ![Alt text](/starter/TDD_cycle_images/04_all_tests_pass.png "All tests pass")



