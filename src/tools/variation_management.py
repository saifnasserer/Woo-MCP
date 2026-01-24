"""
Fixed Product Variation Management Tools for WooCommerce MCP Server
Based on WooCommerce REST API v3 Documentation
"""
from typing import Optional, Dict, Any, List
import json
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


def create_variations_with_correct_pricing(
    product_id: int,
    attribute_combinations: List[Dict[str, str]],
    base_price: str,
    pricing_rules: Dict[str, Any],
    sku_prefix: Optional[str] = None,
    stock_status: str = "instock",
    stock_quantity: Optional[int] = None
) -> str:
    """
    Create multiple variations with correct WooCommerce API format and pricing.
    
    Based on WooCommerce REST API v3 documentation:
    https://woocommerce.github.io/woocommerce-rest-api-docs/#product-variations
    
    Args:
        product_id: The product ID to create variations for
        attribute_combinations: List of attribute combinations
        base_price: Base price for variations
        pricing_rules: Pricing rules dict with multiple formats:
            - "attribute:value": price (e.g., "RAM:16GB": "500")
            - "attribute": {"value": price} (e.g., "RAM": {"16GB": "500", "32GB": "1000"})
        sku_prefix: Optional prefix for SKU generation
        stock_status: Stock status for all variations
        stock_quantity: Stock quantity for all variations
    """
    try:
        client = get_woo_client()
        
        # Get product attributes to validate
        product_attributes = client.get_product_attributes(product_id)
        if not product_attributes:
            return f"No attributes found for product ID {product_id}. Please add attributes to the product first."
        
        # Debug: Show available attributes
        debug_info = f"Available attributes for product {product_id}:\n"
        for attr in product_attributes:
            debug_info += f"- ID: {attr.get('id')}, Name: '{attr.get('name')}', Slug: '{attr.get('slug')}'\n"
        
        results = []
        errors = []
        
        for i, combination in enumerate(attribute_combinations):
            try:
                # Build attributes array for this variation (WooCommerce API format)
                attributes = []
                for attr_name, attr_value in combination.items():
                    # Find the attribute by name (case-insensitive)
                    found_attr = None
                    for attr in product_attributes:
                        attr_name_clean = attr.get('name', '').strip()
                        if attr_name_clean.lower() == attr_name.lower():
                            found_attr = attr
                            break
                    
                    if found_attr:
                        # WooCommerce REST API v3 format for variation attributes
                        attributes.append({
                            'id': found_attr.get('id'),
                            'name': found_attr.get('name'),
                            'option': attr_value
                        })
                    else:
                        # Try to find by slug as fallback
                        for attr in product_attributes:
                            if attr.get('slug', '').lower() == attr_name.lower():
                                found_attr = attr
                                break
                        
                        if found_attr:
                            attributes.append({
                                'id': found_attr.get('id'),
                                'name': found_attr.get('name'),
                                'option': attr_value
                            })
                        else:
                            errors.append(f"Attribute '{attr_name}' not found. Available: {[a.get('name') for a in product_attributes]}")
                            continue
                
                if not attributes:
                    errors.append(f"No valid attributes found for combination {i+1}: {combination}")
                    continue
                
                # Calculate price using enhanced pricing logic
                price = calculate_correct_variation_price(base_price, combination, pricing_rules)
                
                # Generate SKU if prefix provided
                sku = None
                if sku_prefix:
                    attr_values = [f"{k}-{v}" for k, v in sorted(combination.items())]
                    sku = f"{sku_prefix}-{'-'.join(attr_values)}"
                
                # Create variation data (WooCommerce REST API v3 format)
                # Try different attribute formats to ensure compatibility
                variation_data = {
                    'regular_price': price,
                    'stock_status': stock_status,
                    'manage_stock': True if stock_quantity else False
                }
                
                # Add attributes in the correct format
                if attributes:
                    variation_data['attributes'] = attributes
                
                # Alternative format: try using attribute IDs directly
                # This is sometimes required for WooCommerce to properly set attributes
                for attr in attributes:
                    attr_id = attr.get('id')
                    attr_option = attr.get('option')
                    if attr_id and attr_option:
                        # Use the attribute ID as key and option as value
                        variation_data[f'attribute_{attr_id}'] = attr_option
                
                if sku:
                    variation_data['sku'] = sku
                if stock_quantity is not None:
                    variation_data['stock_quantity'] = stock_quantity
                
                # Debug: Show variation data being sent
                debug_variation = f"Creating variation {i+1}:\n"
                debug_variation += f"  Attributes: {attributes}\n"
                debug_variation += f"  Price: {price}\n"
                debug_variation += f"  SKU: {sku}\n"
                
                # Create the variation using WooCommerce API
                created_variation = client.create_variation(product_id, variation_data)
                
                # Verify the variation was created with correct price
                if created_variation.get('regular_price') != price:
                    errors.append(f"Price mismatch for variation {combination}: expected {price}, got {created_variation.get('regular_price')}")
                
                results.append(f"✅ Created variation ID {created_variation['id']} - {combination} - Price: {price}")
                
            except Exception as e:
                errors.append(f"Failed to create variation for combination {combination}: {str(e)}")
        
        # Generate enhanced summary
        result = f"🎉 **Variation Creation Results (Fixed)**\n\n"
        result += f"Product ID: {product_id}\n"
        result += f"Base Price: {base_price}\n"
        result += f"Successful creations: {len(results)}\n"
        result += f"Errors: {len(errors)}\n\n"
        
        result += debug_info + "\n"
        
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
        return f"Error creating variations: {str(e)}"


def calculate_correct_variation_price(base_price: str, combination: Dict[str, str], pricing_rules: Dict[str, Any]) -> str:
    """
    Calculate variation price using correct pricing logic.
    
    Args:
        base_price: Base price as string
        combination: Attribute combination dict
        pricing_rules: Pricing rules dict
        
    Returns:
        Calculated price as string
    """
    try:
        base_price_float = float(base_price)
        total_price = base_price_float
        
        # Method 1: Check for exact combination match
        combination_key = ", ".join([f"{k}:{v}" for k, v in sorted(combination.items())])
        if combination_key in pricing_rules:
            return str(pricing_rules[combination_key])
        
        # Method 2: Check for individual attribute:value pricing
        for attr_name, attr_value in combination.items():
            attr_price_key = f"{attr_name}:{attr_value}"
            if attr_price_key in pricing_rules:
                attr_price = float(pricing_rules[attr_price_key])
                total_price += attr_price
                continue
            
            # Method 3: Check for attribute-specific pricing dict
            if attr_name in pricing_rules:
                attr_prices = pricing_rules[attr_name]
                if isinstance(attr_prices, dict) and attr_value in attr_prices:
                    attr_price = float(attr_prices[attr_value])
                    total_price += attr_price
                    continue
        
        return str(total_price)
        
    except (ValueError, TypeError) as e:
        # Fallback to base price if calculation fails
        return base_price


def debug_product_attributes(product_id: int) -> str:
    """Debug function to show product attributes and help troubleshoot variation creation."""
    try:
        client = get_woo_client()
        product_attributes = client.get_product_attributes(product_id)
        
        if not product_attributes:
            return f"No attributes found for product ID {product_id}."
        
        result = f"🔍 **Product Attributes Debug for Product ID {product_id}**\n\n"
        result += f"Found {len(product_attributes)} attributes:\n\n"
        
        for i, attr in enumerate(product_attributes, 1):
            result += f"**Attribute {i}:**\n"
            result += f"  - ID: {attr.get('id')}\n"
            result += f"  - Name: '{attr.get('name')}'\n"
            result += f"  - Slug: '{attr.get('slug')}'\n"
            result += f"  - Type: {attr.get('type')}\n"
            result += f"  - Order: {attr.get('order')}\n"
            result += f"  - Visible: {attr.get('visible')}\n"
            result += f"  - Variation: {attr.get('variation')}\n"
            
            # Show options if available
            if attr.get('options'):
                result += f"  - Options: {attr.get('options')}\n"
            
            result += "\n"
        
        return result
        
    except Exception as e:
        return f"Error debugging product attributes: {str(e)}"


def test_variation_creation(product_id: int) -> str:
    """Test function to debug variation creation with detailed API call information."""
    try:
        client = get_woo_client()
        
        # Get product attributes
        product_attributes = client.get_product_attributes(product_id)
        if not product_attributes:
            return f"No attributes found for product ID {product_id}."
        
        # Test with a simple single attribute variation
        test_combination = {"مساحة الرامات": "8 جيجا"}
        
        # Build attributes array
        attributes = []
        for attr_name, attr_value in test_combination.items():
            found_attr = None
            for attr in product_attributes:
                if attr.get('name', '').strip().lower() == attr_name.lower():
                    found_attr = attr
                    break
            
            if found_attr:
                attributes.append({
                    'id': found_attr.get('id'),
                    'name': found_attr.get('name'),
                    'option': attr_value
                })
        
        # Create test variation data with improved attribute format
        variation_data = {
            'regular_price': '17000',
            'stock_status': 'instock',
            'manage_stock': True,
            'stock_quantity': 10
        }
        
        # Add attributes in the correct format
        if attributes:
            variation_data['attributes'] = attributes
            
            # Alternative format: try using attribute IDs directly
            for attr in attributes:
                attr_id = attr.get('id')
                attr_option = attr.get('option')
                if attr_id and attr_option:
                    variation_data[f'attribute_{attr_id}'] = attr_option
        
        result = f"🧪 **Test Variation Creation for Product ID {product_id}**\n\n"
        result += f"**Test Combination:** {test_combination}\n\n"
        result += f"**Attributes to Send:**\n"
        for attr in attributes:
            result += f"  - ID: {attr['id']}, Name: '{attr['name']}', Option: '{attr['option']}'\n"
        
        result += f"\n**Full Variation Data:**\n"
        result += f"```json\n{json.dumps(variation_data, indent=2, ensure_ascii=False)}\n```\n\n"
        
        # Try to create the variation
        try:
            created_variation = client.create_variation(product_id, variation_data)
            result += f"✅ **Variation Created Successfully!**\n"
            result += f"Variation ID: {created_variation.get('id')}\n"
            result += f"Price: {created_variation.get('regular_price')}\n"
            result += f"Attributes: {created_variation.get('attributes', [])}\n"
            
            # Check if attributes were set correctly
            if created_variation.get('attributes'):
                result += f"\n**Created Attributes:**\n"
                for attr in created_variation['attributes']:
                    result += f"  - ID: {attr.get('id')}, Name: '{attr.get('name')}', Option: '{attr.get('option')}'\n"
            else:
                result += f"\n❌ **Warning: No attributes found in created variation!**\n"
            
        except Exception as e:
            result += f"❌ **Error creating variation:** {str(e)}\n"
        
        return result
        
    except Exception as e:
        return f"Error in test variation creation: {str(e)}"


def create_laptop_variations_example(
    product_id: int,
    base_price: str = "2000"
) -> str:
    """
    Example function to create laptop variations with RAM and Storage options.
    
    Based on the variations file provided:
    - RAM: 8GB (+500), 16GB (+1000), 32GB (+2000)
    - Storage: 256GB (+800), 512GB (+1500), 1TB (+2500)
    """
    
    # Define attribute combinations using Arabic names
    attribute_combinations = [
        {"مساحة الرامات": "8 جيجا", "مساحة الهارد": "256 جيجا"},
        {"مساحة الرامات": "8 جيجا", "مساحة الهارد": "512 جيجا"},
        {"مساحة الرامات": "8 جيجا", "مساحة الهارد": "1 تيرا"},
        {"مساحة الرامات": "16 جيجا", "مساحة الهارد": "256 جيجا"},
        {"مساحة الرامات": "16 جيجا", "مساحة الهارد": "512 جيجا"},
        {"مساحة الرامات": "16 جيجا", "مساحة الهارد": "1 تيرا"},
        {"مساحة الرامات": "32 جيجا", "مساحة الهارد": "256 جيجا"},
        {"مساحة الرامات": "32 جيجا", "مساحة الهارد": "512 جيجا"},
        {"مساحة الرامات": "32 جيجا", "مساحة الهارد": "1 تيرا"}
    ]
    
    # Define pricing rules based on the variations file using Arabic names
    pricing_rules = {
        # RAM pricing (مساحة الرامات)
        "مساحة الرامات:8 جيجا": "500",
        "مساحة الرامات:16 جيجا": "1000", 
        "مساحة الرامات:32 جيجا": "2000",
        
        # Storage pricing (مساحة الهارد)
        "مساحة الهارد:256 جيجا": "800",
        "مساحة الهارد:512 جيجا": "1500",
        "مساحة الهارد:1 تيرا": "2500"
    }
    
    return create_variations_with_correct_pricing(
        product_id=product_id,
        attribute_combinations=attribute_combinations,
        base_price=base_price,
        pricing_rules=pricing_rules,
        sku_prefix="LAPTOP",
        stock_status="instock",
        stock_quantity=10
    )


def create_dell_variations_example(
    product_id: int,
    base_price: str = "16500"
) -> str:
    """
    Create Dell Precision 5550 variations with Arabic attributes.
    
    Based on your product attributes:
    - مساحة الرامات (RAM): 8 جيجا, 16 جيجا, 32 جيجا
    - مساحة الهارد (Storage): 256 جيجا, 512 جيجا, 1 تيرا
    """
    
    # Define attribute combinations using the correct Arabic names
    attribute_combinations = [
        {"مساحة الرامات": "8 جيجا", "مساحة الهارد": "256 جيجا"},
        {"مساحة الرامات": "8 جيجا", "مساحة الهارد": "512 جيجا"},
        {"مساحة الرامات": "8 جيجا", "مساحة الهارد": "1 تيرا"},
        {"مساحة الرامات": "16 جيجا", "مساحة الهارد": "256 جيجا"},
        {"مساحة الرامات": "16 جيجا", "مساحة الهارد": "512 جيجا"},
        {"مساحة الرامات": "16 جيجا", "مساحة الهارد": "1 تيرا"},
        {"مساحة الرامات": "32 جيجا", "مساحة الهارد": "256 جيجا"},
        {"مساحة الرامات": "32 جيجا", "مساحة الهارد": "512 جيجا"},
        {"مساحة الرامات": "32 جيجا", "مساحة الهارد": "1 تيرا"}
    ]
    
    # Define pricing rules based on your variations file
    pricing_rules = {
        # RAM pricing (مساحة الرامات) - based on your variations file
        "مساحة الرامات:8 جيجا": "500",
        "مساحة الرامات:16 جيجا": "1000", 
        "مساحة الرامات:32 جيجا": "2000",
        
        # Storage pricing (مساحة الهارد) - based on your variations file
        "مساحة الهارد:256 جيجا": "800",
        "مساحة الهارد:512 جيجا": "1500",
        "مساحة الهارد:1 تيرا": "2500"
    }
    
    return create_variations_with_correct_pricing(
        product_id=product_id,
        attribute_combinations=attribute_combinations,
        base_price=base_price,
        pricing_rules=pricing_rules,
        sku_prefix="Dell-5550",
        stock_status="instock",
        stock_quantity=10
    )
