import sys
import os
import json
import logging
from datetime import datetime

# Add src directory to path
current_dir = os.path.dirname(os.path.abspath(__file__))
src_dir = os.path.join(current_dir, 'src')
sys.path.append(src_dir)

try:
    from woo_client import WooClient
except ImportError as e:
    print(f"Error: Could not import WooClient. Tested path: {src_dir}")
    print(f"Exception: {e}")
    sys.exit(1)

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def verify_orders_customers():
    client = WooClient()
    
    print("\nStarting Verification: Orders & Customers")
    print("=========================================")

    # 1. Create a Test Customer
    print("\n1. Creating Test Customer...")
    timestamp = int(datetime.now().timestamp())
    customer_data = {
        "email": f"test_user_{timestamp}@example.com",
        "first_name": "Test",
        "last_name": "User",
        "username": f"test_user_{timestamp}",
        "billing": {
            "first_name": "Test",
            "last_name": "User",
            "address_1": "123 Test St",
            "city": "Test City",
            "country": "US",
            "email": f"test_user_{timestamp}@example.com",
            "phone": "555-0123"
        }
    }
    
    try:
        new_customer = client.create_customer(customer_data)
        customer_id = new_customer['id']
        print(f"✅ Created Customer ID: {customer_id}")
    except Exception as e:
        print(f"❌ Failed to create customer: {e}")
        return

    # 2. Update the Customer
    print("\n2. Updating Customer...")
    update_data = {
        "shipping": {
            "first_name": "Test",
            "last_name": "User",
            "address_1": "456 Shipping Ln",
            "city": "Ship City",
            "country": "US"
        }
    }
    try:
        updated_customer = client.update_customer(customer_id, update_data)
        if updated_customer['shipping']['address_1'] == "456 Shipping Ln":
            print(f"✅ Updated Customer Shipping Address")
        else:
            print(f"❌ Customer update mismatch")
    except Exception as e:
        print(f"❌ Failed to update customer: {e}")

    # 3. Create an Order for the Customer
    print("\n3. Creating Order...")
    
    # Get a valid product first
    try:
        products = client.get_products(per_page=1)
        if not products:
            print("❌ No products found to verify order creation.")
            return
        product_id = products[0]['id']
        print(f"Using Product ID {product_id} for test order.")
    except Exception as e:
        print(f"❌ Failed to fetch products: {e}")
        return

    order_data = {
        "payment_method": "bacs",
        "payment_method_title": "Direct Bank Transfer",
        "set_paid": False,
        "customer_id": customer_id,
        "billing": new_customer['billing'],
        "line_items": [
            {
                "product_id": product_id,
                "quantity": 1
            }
        ]
    }
    
    try:
        new_order = client.create_order(order_data)
        order_id = new_order['id']
        print(f"✅ Created Order ID: {order_id} for Customer {customer_id}")
    except Exception as e:
        print(f"❌ Failed to create order: {e}")
        return

    # 4. Update Order Status
    print("\n4. Updating Order Status...")
    try:
        updated_order = client.update_order(order_id, {"status": "completed"})
        if updated_order['status'] == "completed":
            print(f"✅ Updated Order Status to 'completed'")
        else:
            print(f"❌ Order status update failed. Got: {updated_order['status']}")
    except Exception as e:
        print(f"❌ Failed to update order: {e}")

    # 5. Verify Retrieval
    print("\n5. Verifying Data retrieval...")
    try:
        # Check Customer
        c = client.get_customer(customer_id)
        print(f"✅ Retrieved Customer {c['id']}")
        
        # Check Order
        o = client.get_order(order_id)
        print(f"✅ Retrieved Order {o['id']} with status {o['status']}")
        
    except Exception as e:
        print(f"❌ Retrieval verification failed: {e}")

    print("\n-----------------------------------------")
    print("Verification Completed.")

if __name__ == "__main__":
    verify_orders_customers()
