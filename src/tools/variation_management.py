"""
Product Variation Management Tools for WooCommerce MCP Server
"""
from typing import Optional, Dict, Any, List
from woo_client import WooClient

_woo_client: Optional[WooClient] = None

def get_woo_client():
    global _woo_client
    if _woo_client is None:
        _woo_client = WooClient()
    return _woo_client


def get_variations(product_id: int, per_page: int = 10) -> str:
    """Get all variations for a specific product."""
    try:
        client = get_woo_client()
        params = {'per_page': min(per_page, 100)}
        
        variations = client.get_variations(product_id, **params)
        
        if not variations:
            return f"No variations found for product ID {product_id}."
        
        result = f"Found {len(variations)} variations for product ID {product_id}:\n\n"
        
        for variation in variations:
            result += f"Variation ID: {variation['id']}\n"
            result += f"SKU: {variation.get('sku', 'N/A')}\n"
            result += f"Price: {variation.get('price', 'N/A')}\n"
            result += f"Regular Price: {variation.get('regular_price', 'N/A')}\n"
            result += f"Sale Price: {variation.get('sale_price', 'N/A')}\n"
            result += f"Stock Status: {variation.get('stock_status', 'N/A')}\n"
            result += f"Stock Quantity: {variation.get('stock_quantity', 'N/A')}\n"
            result += f"Manage Stock: {variation.get('manage_stock', False)}\n"
            
            # Display attributes
            if variation.get('attributes'):
                result += "Attributes:\n"
                for attr in variation['attributes']:
                    result += f"  - {attr.get('name', 'Unknown')}: {attr.get('option', 'N/A')}\n"
            
            result += "\n"
        
        return result
        
    except Exception as e:
        return f"Error fetching variations: {str(e)}"


def get_variation_by_id(product_id: int, variation_id: int) -> str:
    """Get detailed information about a specific variation."""
    try:
        client = get_woo_client()
        variation = client.get_variation_by_id(product_id, variation_id)
        
        if not variation:
            return f"Variation ID {variation_id} not found for product ID {product_id}."
        
        result = f"Variation Details (ID: {variation['id']})\n"
        result += f"{'=' * 40}\n\n"
        result += f"Product ID: {product_id}\n"
        result += f"SKU: {variation.get('sku', 'N/A')}\n"
        result += f"Price: {variation.get('price', 'N/A')}\n"
        result += f"Regular Price: {variation.get('regular_price', 'N/A')}\n"
        result += f"Sale Price: {variation.get('sale_price', 'N/A')}\n"
        result += f"Stock Status: {variation.get('stock_status', 'N/A')}\n"
        result += f"Stock Quantity: {variation.get('stock_quantity', 'N/A')}\n"
        result += f"Manage Stock: {variation.get('manage_stock', False)}\n"
        result += f"Weight: {variation.get('weight', 'N/A')}\n"
        result += f"Dimensions: {variation.get('dimensions', {})}\n\n"
        
        # Display attributes
        if variation.get('attributes'):
            result += "Attributes:\n"
            for attr in variation['attributes']:
                result += f"  - {attr.get('name', 'Unknown')}: {attr.get('option', 'N/A')}\n"
            result += "\n"
        
        # Display images
        if variation.get('image'):
            result += f"Variation Image: {variation['image']['src']}\n\n"
        
        # Display description
        if variation.get('description'):
            result += f"Description:\n{variation['description']}\n\n"
        
        return result
        
    except Exception as e:
        return f"Error fetching variation: {str(e)}"


def create_variation(
    product_id: int,
    regular_price: str,
    attributes: List[Dict[str, Any]],
    sku: Optional[str] = None,
    sale_price: Optional[str] = None,
    stock_status: str = "instock",
    stock_quantity: Optional[int] = None,
    manage_stock: bool = False,
    weight: Optional[str] = None,
    description: Optional[str] = None
) -> str:
    """Create a new variation for a product."""
    try:
        client = get_woo_client()
        
        # Build variation data
        variation_data = {
            'regular_price': regular_price,
            'attributes': attributes,
            'stock_status': stock_status,
            'manage_stock': manage_stock
        }
        
        if sku:
            variation_data['sku'] = sku
        if sale_price:
            variation_data['sale_price'] = sale_price
        if stock_quantity is not None:
            variation_data['stock_quantity'] = stock_quantity
        if weight:
            variation_data['weight'] = weight
        if description:
            variation_data['description'] = description
        
        # Create variation
        created_variation = client.create_variation(product_id, variation_data)
        
        result = f"✅ Successfully created variation!\n\n"
        result += f"Variation ID: {created_variation['id']}\n"
        result += f"Product ID: {product_id}\n"
        result += f"SKU: {created_variation.get('sku', 'N/A')}\n"
        result += f"Price: {created_variation.get('price', 'N/A')}\n"
        result += f"Regular Price: {created_variation.get('regular_price', 'N/A')}\n"
        if sale_price:
            result += f"Sale Price: {created_variation.get('sale_price', 'N/A')}\n"
        result += f"Stock Status: {created_variation.get('stock_status', 'N/A')}\n"
        if stock_quantity is not None:
            result += f"Stock Quantity: {created_variation.get('stock_quantity', 'N/A')}\n"
        
        # Display attributes
        if created_variation.get('attributes'):
            result += "\nAttributes:\n"
            for attr in created_variation['attributes']:
                result += f"  - {attr.get('name', 'Unknown')}: {attr.get('option', 'N/A')}\n"
        
        return result
        
    except Exception as e:
        return f"Error creating variation: {str(e)}"


def update_variation(
    product_id: int,
    variation_id: int,
    regular_price: Optional[str] = None,
    sale_price: Optional[str] = None,
    sku: Optional[str] = None,
    stock_status: Optional[str] = None,
    stock_quantity: Optional[int] = None,
    manage_stock: Optional[bool] = None,
    weight: Optional[str] = None,
    description: Optional[str] = None,
    attributes: Optional[List[Dict[str, Any]]] = None
) -> str:
    """Update an existing variation."""
    try:
        client = get_woo_client()
        update_data = {}
        
        if regular_price is not None:
            update_data['regular_price'] = regular_price
        if sale_price is not None:
            update_data['sale_price'] = sale_price
        if sku is not None:
            update_data['sku'] = sku
        if stock_status is not None:
            update_data['stock_status'] = stock_status
        if stock_quantity is not None:
            update_data['stock_quantity'] = stock_quantity
        if manage_stock is not None:
            update_data['manage_stock'] = manage_stock
        if weight is not None:
            update_data['weight'] = weight
        if description is not None:
            update_data['description'] = description
        if attributes is not None:
            update_data['attributes'] = attributes
        
        if not update_data:
            return "Error: No update data provided"
        
        # Perform update
        updated_variation = client.update_variation(product_id, variation_id, update_data)
        
        result = f"✅ Successfully updated variation ID {variation_id}:\n\n"
        
        if regular_price is not None:
            result += f"✅ Regular price updated to {regular_price}\n"
        if sale_price is not None:
            result += f"✅ Sale price updated to {sale_price}\n"
        if sku is not None:
            result += f"✅ SKU updated to {sku}\n"
        if stock_status is not None:
            result += f"✅ Stock status updated to {stock_status}\n"
        if stock_quantity is not None:
            result += f"✅ Stock quantity updated to {stock_quantity}\n"
        if manage_stock is not None:
            result += f"✅ Manage stock updated to {manage_stock}\n"
        if weight is not None:
            result += f"✅ Weight updated to {weight}\n"
        if description is not None:
            result += f"✅ Description updated\n"
        if attributes is not None:
            result += f"✅ Attributes updated\n"
        
        result += f"\nCurrent Price: {updated_variation.get('price', 'N/A')}\n"
        result += f"Current Stock Status: {updated_variation.get('stock_status', 'N/A')}\n"
        
        return result
        
    except Exception as e:
        return f"Error updating variation: {str(e)}"


def delete_variation(product_id: int, variation_id: int) -> str:
    """Delete a variation."""
    try:
        client = get_woo_client()
        
        # Get variation details before deletion for confirmation
        variation = client.get_variation_by_id(product_id, variation_id)
        if not variation:
            return f"Variation ID {variation_id} not found for product ID {product_id}."
        
        # Delete variation
        success = client.delete_variation(product_id, variation_id)
        
        if success:
            result = f"✅ Successfully deleted variation!\n\n"
            result += f"Deleted Variation ID: {variation_id}\n"
            result += f"Product ID: {product_id}\n"
            result += f"SKU: {variation.get('sku', 'N/A')}\n"
            result += f"Price: {variation.get('price', 'N/A')}\n"
            
            # Display attributes that were deleted
            if variation.get('attributes'):
                result += "\nDeleted Attributes:\n"
                for attr in variation['attributes']:
                    result += f"  - {attr.get('name', 'Unknown')}: {attr.get('option', 'N/A')}\n"
            
            return result
        else:
            return f"Failed to delete variation ID {variation_id}"
        
    except Exception as e:
        return f"Error deleting variation: {str(e)}"


def get_product_attributes(product_id: int) -> str:
    """Get available attributes for a product (useful for creating variations)."""
    try:
        client = get_woo_client()
        attributes = client.get_product_attributes(product_id)
        
        if not attributes:
            return f"No attributes found for product ID {product_id}."
        
        result = f"Available attributes for product ID {product_id}:\n\n"
        
        for attr in attributes:
            result += f"Attribute ID: {attr.get('id', 'N/A')}\n"
            result += f"Name: {attr.get('name', 'N/A')}\n"
            result += f"Slug: {attr.get('slug', 'N/A')}\n"
            result += f"Type: {attr.get('type', 'N/A')}\n"
            result += f"Order by: {attr.get('order_by', 'N/A')}\n"
            result += f"Has archives: {attr.get('has_archives', False)}\n"
            
            # Display options if available
            if attr.get('options'):
                result += f"Options: {', '.join(attr['options'])}\n"
            
            result += "\n"
        
        return result
        
    except Exception as e:
        return f"Error fetching product attributes: {str(e)}"


def bulk_variation_operations(operations: List[Dict[str, Any]]) -> str:
    """Perform bulk operations on variations (create, update, delete)."""
    try:
        client = get_woo_client()
        results = []
        errors = []
        
        for operation in operations:
            try:
                op_type = operation.get('operation')
                product_id = operation.get('product_id')
                
                if not op_type or not product_id:
                    errors.append("Missing operation type or product_id")
                    continue
                
                if op_type == 'create':
                    variation_data = operation.get('data', {})
                    if not variation_data.get('regular_price') or not variation_data.get('attributes'):
                        errors.append("Create operation missing required fields: regular_price, attributes")
                        continue
                    
                    created = client.create_variation(product_id, variation_data)
                    results.append(f"✅ Created variation ID {created['id']} for product {product_id}")
                
                elif op_type == 'update':
                    variation_id = operation.get('variation_id')
                    update_data = operation.get('data', {})
                    
                    if not variation_id:
                        errors.append("Update operation missing variation_id")
                        continue
                    
                    if not update_data:
                        errors.append("Update operation missing data")
                        continue
                    
                    updated = client.update_variation(product_id, variation_id, update_data)
                    results.append(f"✅ Updated variation ID {variation_id} for product {product_id}")
                
                elif op_type == 'delete':
                    variation_id = operation.get('variation_id')
                    
                    if not variation_id:
                        errors.append("Delete operation missing variation_id")
                        continue
                    
                    success = client.delete_variation(product_id, variation_id)
                    if success:
                        results.append(f"✅ Deleted variation ID {variation_id} for product {product_id}")
                    else:
                        errors.append(f"Failed to delete variation ID {variation_id}")
                
                else:
                    errors.append(f"Unknown operation type: {op_type}")
                    
            except Exception as e:
                errors.append(f"Failed to process operation: {str(e)}")
        
        # Generate summary
        result = f"Bulk Variation Operations Results\n"
        result += f"{'=' * 35}\n\n"
        result += f"Successful operations: {len(results)}\n"
        result += f"Errors: {len(errors)}\n\n"
        
        if results:
            result += "Successful Operations:\n"
            for success in results:
                result += f"{success}\n"
            result += "\n"
        
        if errors:
            result += "Errors:\n"
            for error in errors:
                result += f"❌ {error}\n"
        
        return result
        
    except Exception as e:
        return f"Error in bulk variation operations: {str(e)}"


def create_variation_with_attributes(
    product_id: int,
    attribute_combinations: List[Dict[str, str]],
    base_price: str,
    price_variations: Optional[Dict[str, str]] = None,
    sku_prefix: Optional[str] = None,
    stock_status: str = "instock",
    stock_quantity: Optional[int] = None
) -> str:
    """
    Create multiple variations with different attribute combinations.
    
    Args:
        product_id: The product ID to create variations for
        attribute_combinations: List of attribute combinations, each containing attribute names and values
        base_price: Base price for variations
        price_variations: Optional dict mapping attribute combinations to specific prices
        sku_prefix: Optional prefix for SKU generation
        stock_status: Stock status for all variations
        stock_quantity: Stock quantity for all variations
    """
    try:
        client = get_woo_client()
        
        # First, get product attributes to validate
        product_attributes = client.get_product_attributes(product_id)
        if not product_attributes:
            return f"No attributes found for product ID {product_id}. Please add attributes to the product first."
        
        results = []
        errors = []
        
        for i, combination in enumerate(attribute_combinations):
            try:
                # Build attributes array for this variation
                attributes = []
                for attr_name, attr_value in combination.items():
                    # Find the attribute ID by name
                    attr_id = None
                    for attr in product_attributes:
                        if attr.get('name', '').lower() == attr_name.lower():
                            attr_id = attr.get('id')
                            break
                    
                    if attr_id:
                        attributes.append({
                            'id': attr_id,
                            'option': attr_value
                        })
                    else:
                        errors.append(f"Attribute '{attr_name}' not found for product {product_id}")
                        continue
                
                if not attributes:
                    errors.append(f"No valid attributes found for combination {i+1}")
                    continue
                
                # Determine price for this variation
                price = base_price
                if price_variations:
                    combination_key = str(sorted(combination.items()))
                    if combination_key in price_variations:
                        price = price_variations[combination_key]
                
                # Generate SKU if prefix provided
                sku = None
                if sku_prefix:
                    attr_values = [f"{k}-{v}" for k, v in sorted(combination.items())]
                    sku = f"{sku_prefix}-{'-'.join(attr_values)}"
                
                # Create variation data
                variation_data = {
                    'regular_price': price,
                    'attributes': attributes,
                    'stock_status': stock_status
                }
                
                if sku:
                    variation_data['sku'] = sku
                if stock_quantity is not None:
                    variation_data['stock_quantity'] = stock_quantity
                    variation_data['manage_stock'] = True
                
                # Create the variation
                created_variation = client.create_variation(product_id, variation_data)
                results.append(f"✅ Created variation ID {created_variation['id']} with attributes: {combination}")
                
            except Exception as e:
                errors.append(f"Failed to create variation for combination {combination}: {str(e)}")
        
        # Generate summary
        result = f"🎉 **Variation Creation Results**\n\n"
        result += f"Product ID: {product_id}\n"
        result += f"Base Price: {base_price}\n"
        result += f"Successful creations: {len(results)}\n"
        result += f"Errors: {len(errors)}\n\n"
        
        if results:
            result += "**Created Variations:**\n"
            for success in results:
                result += f"{success}\n"
            result += "\n"
        
        if errors:
            result += "**Errors:**\n"
            for error in errors:
                result += f"❌ {error}\n"
        
        return result
        
    except Exception as e:
        return f"Error creating variations with attributes: {str(e)}"



