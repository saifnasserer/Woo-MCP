"""
Order Management Tools for WooCommerce MCP Server
"""
from typing import Optional, Dict, Any, List
from woo_client import WooClient

_woo_client: Optional[WooClient] = None

def get_woo_client():
    global _woo_client
    if _woo_client is None:
        _woo_client = WooClient()
    return _woo_client


def get_orders(status: Optional[str] = None, customer: Optional[int] = None, per_page: int = 10) -> str:
    """Get orders from WooCommerce store with filtering options."""
    try:
        client = get_woo_client()
        params = {'per_page': min(per_page, 100)}

        if status:
            params['status'] = status
        if customer:
            params['customer'] = customer

        orders = client.get_orders(**params)

        if not orders:
            return "No orders found matching the criteria."

        result = f"Found {len(orders)} orders:\n\n"

        for order in orders:
            result += f"Order ID: {order['id']}\n"
            result += f"Status: {order['status']}\n"
            result += f"Total: {order['total']} {order['currency']}\n"
            result += f"Customer ID: {order['customer_id']}\n"
            result += f"Date Created: {order['date_created']}\n"
            
            # Billing info summary
            billing = order.get('billing', {})
            name = f"{billing.get('first_name', '')} {billing.get('last_name', '')}".strip()
            result += f"Customer Name: {name or 'Guest'}\n"
            
            result += "\n"

        return result
    except Exception as e:
        return f"Error fetching orders: {str(e)}"


def get_order_by_id(order_id: int) -> str:
    """Get detailed information about a specific order."""
    try:
        client = get_woo_client()
        order = client.get_order(order_id)
        
        result = f"Order Details (ID: {order['id']})\n"
        result += f"{'=' * 40}\n\n"
        result += f"Status: {order['status']}\n"
        result += f"Total: {order['total']} {order['currency']}\n"
        result += f"Date Created: {order['date_created']}\n"
        result += f"Payment Method: {order.get('payment_method_title', 'N/A')}\n\n"

        # Billing Info
        billing = order.get('billing', {})
        result += "Billing Address:\n"
        result += f"{billing.get('first_name', '')} {billing.get('last_name', '')}\n"
        result += f"{billing.get('address_1', '')}\n"
        if billing.get('address_2'):
            result += f"{billing.get('address_2')}\n"
        result += f"{billing.get('city', '')}, {billing.get('state', '')} {billing.get('postcode', '')}\n"
        result += f"Email: {billing.get('email', 'N/A')}\n"
        result += f"Phone: {billing.get('phone', 'N/A')}\n\n"

        # Line Items
        result += "Line Items:\n"
        for item in order.get('line_items', []):
            result += f"- {item.get('name')} x {item.get('quantity')} @ {item.get('total')}\n"
        
        return result

    except Exception as e:
        return f"Error fetching order: {str(e)}"


def create_order(
    payment_method: str = "bacs",
    payment_method_title: str = "Direct Bank Transfer",
    set_paid: bool = False,
    billing: Dict[str, Any] = None,
    shipping: Dict[str, Any] = None,
    line_items: List[Dict[str, Any]] = None,
    status: str = "pending"
) -> str:
    """Create a new order programmatically."""
    try:
        client = get_woo_client()
        
        # Build order data
        order_data = {
            'payment_method': payment_method,
            'payment_method_title': payment_method_title,
            'set_paid': set_paid,
            'status': status
        }
        
        if billing:
            order_data['billing'] = billing
        if shipping:
            order_data['shipping'] = shipping
        if line_items:
            order_data['line_items'] = line_items
            
        created_order = client.create_order(order_data)
        
        result = f"✅ Order Created Successfully!\n\n"
        result += f"Order ID: {created_order['id']}\n"
        result += f"Status: {created_order['status']}\n"
        result += f"Total: {created_order['total']} {created_order['currency']}\n"
        
        return result
        
    except Exception as e:
        return f"Error creating order: {str(e)}"


def update_order(
    order_id: int,
    status: Optional[str] = None,
    note: Optional[str] = None
) -> str:
    """Update an order's status or add a note."""
    try:
        client = get_woo_client()
        update_data = {}
        
        if status:
            update_data['status'] = status
            
        if not update_data and not note:
            return "No update data provided."
            
        result = ""
        
        if update_data:
            updated_order = client.update_order(order_id, update_data)
            result += f"✅ Order status updated to {updated_order['status']}\n"
            
        if note:
            # Note: Adding order notes needs a separate endpoint in pure Woo API usually, 
            # but 'customer_note' field exists in order object for customer-facing notes.
            # For internal notes, we would need a specific endpoint implementation.
            # Here we assume updating 'customer_note' for simplicity or will implement add_note helper if needed.
            # Let's try updating customer note first.
            note_data = {'customer_note': note}
            client.update_order(order_id, note_data)
            result += f"✅ Customer note added\n"
            
        return result or "Order updated."

    except Exception as e:
        return f"Error updating order: {str(e)}"


def delete_order(order_id: int) -> str:
    """Delete an order."""
    try:
        client = get_woo_client()
        if client.delete_order(order_id):
            return f"✅ Order {order_id} deleted successfully."
        else:
            return f"❌ Failed to delete order {order_id}."
    except Exception as e:
        return f"Error deleting order: {str(e)}"
