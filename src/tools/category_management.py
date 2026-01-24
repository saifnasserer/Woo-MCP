"""
Category Management Tools for WooCommerce MCP Server
"""
from typing import Optional, Dict, Any, List
from woo_client import WooClient

_woo_client: Optional[WooClient] = None

def get_woo_client():
    global _woo_client
    if _woo_client is None:
        _woo_client = WooClient()
    return _woo_client


def get_categories(per_page: int = 50, search: Optional[str] = None) -> str:
    """Get product categories from WooCommerce store."""
    try:
        client = get_woo_client()
        params = {'per_page': min(per_page, 100)}
        if search:
            params['search'] = search
            
        categories = client.get_categories(**params)
        
        if not categories:
            return "No categories found."
            
        result = f"Found {len(categories)} categories:\n\n"
        
        for category in categories:
            result += f"ID: {category['id']}\n"
            result += f"Name: {category['name']}\n"
            result += f"Slug: {category['slug']}\n"
            result += f"Count: {category['count']}\n"
            if category['parent']:
                result += f"Parent ID: {category['parent']}\n"
            result += "\n"
            
        return result
    except Exception as e:
        return f"Error fetching categories: {str(e)}"


def create_category(
    name: str,
    description: Optional[str] = None,
    parent: int = 0,
    image_id: Optional[int] = None
) -> str:
    """Create a new product category."""
    try:
        client = get_woo_client()
        
        data = {
            'name': name,
            'parent': parent
        }
        
        if description:
            data['description'] = description
            
        if image_id:
            data['image'] = {'id': image_id}
            
        new_category = client.create_category(data)
        
        result = f"✅ Category Created Successfully!\n"
        result += f"ID: {new_category['id']}\n"
        result += f"Name: {new_category['name']}\n"
        result += f"Slug: {new_category['slug']}\n"
        
        return result
        
    except Exception as e:
        return f"Error creating category: {str(e)}"


def update_category(
    category_id: int,
    name: Optional[str] = None,
    description: Optional[str] = None,
    parent: Optional[int] = None,
    image_id: Optional[int] = None
) -> str:
    """Update an existing category."""
    try:
        client = get_woo_client()
        update_data = {}
        
        if name: update_data['name'] = name
        if description: update_data['description'] = description
        if parent is not None: update_data['parent'] = parent
        if image_id: update_data['image'] = {'id': image_id}
        
        if not update_data:
            return "No data provided for update."
            
        updated_category = client.update_category(category_id, update_data)
        return f"✅ Category {category_id} updated: {updated_category['name']}"

    except Exception as e:
        return f"Error updating category: {str(e)}"


def delete_category(category_id: int) -> str:
    """Delete a category."""
    try:
        client = get_woo_client()
        if client.delete_category(category_id):
            return f"✅ Category {category_id} deleted successfully."
        else:
            return f"❌ Failed to delete category {category_id}."
    except Exception as e:
        return f"Error deleting category: {str(e)}"
