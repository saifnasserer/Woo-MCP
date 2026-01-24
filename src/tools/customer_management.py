"""
Customer Management Tools for WooCommerce MCP Server
"""
from typing import Optional, Dict, Any, List
from woo_client import WooClient

_woo_client: Optional[WooClient] = None

def get_woo_client():
    global _woo_client
    if _woo_client is None:
        _woo_client = WooClient()
    return _woo_client


def get_customers(search: Optional[str] = None, role: Optional[str] = "all", per_page: int = 10) -> str:
    """Get customers from WooCommerce store with search and filtering."""
    try:
        client = get_woo_client()
        params = {'per_page': min(per_page, 100), 'role': role}
        
        if search:
            params['search'] = search
            
        customers = client.get_customers(**params)
        
        if not customers:
            return f"No customers found matching '{search}'." if search else "No customers found."
            
        result = f"Found {len(customers)} customers:\n\n"
        
        for customer in customers:
            result += f"ID: {customer['id']}\n"
            result += f"Name: {customer['first_name']} {customer['last_name']}\n"
            result += f"Email: {customer['email']}\n"
            result += f"Username: {customer['username']}\n"
            result += f"Role: {customer.get('role', 'customer')}\n"
            result += f"Date Created: {customer['date_created']}\n"
            
            billing = customer.get('billing', {})
            if billing.get('city'):
                result += f"Location: {billing.get('city')}, {billing.get('country')}\n"
                
            result += "\n"
            
        return result

    except Exception as e:
        return f"Error fetching customers: {str(e)}"


def get_customer_by_id(customer_id: int) -> str:
    """Get detailed profile for a specific customer."""
    try:
        client = get_woo_client()
        customer = client.get_customer(customer_id)
        
        result = f"Customer Profile (ID: {customer['id']})\n"
        result += f"{'=' * 40}\n\n"
        result += f"Username: {customer['username']}\n"
        result += f"Email: {customer['email']}\n"
        result += f"Name: {customer['first_name']} {customer['last_name']}\n"
        result += f"Role: {customer.get('role', 'customer')}\n"
        result += f"Date Created: {customer['date_created']}\n\n"
        
        # Billing Address
        billing = customer.get('billing', {})
        result += "Billing Address:\n"
        result += f"{billing.get('first_name', '')} {billing.get('last_name', '')}\n"
        result += f"{billing.get('company', '')}\n"
        result += f"{billing.get('address_1', '')}\n"
        result += f"{billing.get('address_2', '')}\n"
        result += f"{billing.get('city', '')}, {billing.get('state', '')} {billing.get('postcode', '')}\n"
        result += f"{billing.get('country', '')}\n"
        result += f"Phone: {billing.get('phone', 'N/A')}\n\n"
        
        # Shipping Address
        shipping = customer.get('shipping', {})
        result += "Shipping Address:\n"
        result += f"{shipping.get('first_name', '')} {shipping.get('last_name', '')}\n"
        result += f"{shipping.get('company', '')}\n"
        result += f"{shipping.get('address_1', '')}\n"
        result += f"{shipping.get('address_2', '')}\n"
        result += f"{shipping.get('city', '')}, {shipping.get('state', '')} {shipping.get('postcode', '')}\n"
        result += f"{shipping.get('country', '')}\n"
        
        return result

    except Exception as e:
        return f"Error fetching customer: {str(e)}"


def create_customer(
    email: str,
    first_name: str,
    last_name: str,
    username: str,
    password: Optional[str] = None,
    billing: Dict[str, Any] = None,
    shipping: Dict[str, Any] = None
) -> str:
    """Register a new customer."""
    try:
        client = get_woo_client()
        
        customer_data = {
            'email': email,
            'first_name': first_name,
            'last_name': last_name,
            'username': username
        }
        
        if password:
            customer_data['password'] = password
            
        if billing:
            customer_data['billing'] = billing
            
        if shipping:
            customer_data['shipping'] = shipping
            
        created_customer = client.create_customer(customer_data)
        
        result = f"✅ Customer Created Successfully!\n"
        result += f"ID: {created_customer['id']}\n"
        result += f"Username: {created_customer['username']}\n"
        result += f"Email: {created_customer['email']}\n"
        
        return result

    except Exception as e:
        return f"Error creating customer: {str(e)}"


def update_customer(
    customer_id: int,
    email: Optional[str] = None,
    first_name: Optional[str] = None,
    last_name: Optional[str] = None,
    billing: Dict[str, Any] = None,
    shipping: Dict[str, Any] = None
) -> str:
    """Update customer information."""
    try:
        client = get_woo_client()
        update_data = {}
        
        if email: update_data['email'] = email
        if first_name: update_data['first_name'] = first_name
        if last_name: update_data['last_name'] = last_name
        if billing: update_data['billing'] = billing
        if shipping: update_data['shipping'] = shipping
        
        if not update_data:
            return "No update data provided."
            
        client.update_customer(customer_id, update_data)
        return f"✅ Customer {customer_id} updated successfully."

    except Exception as e:
        return f"Error updating customer: {str(e)}"
