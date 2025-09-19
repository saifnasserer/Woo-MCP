"""
Product Management Tools for WooCommerce MCP Server
"""
from typing import Optional, Dict, Any, List
from woo_client import WooClient

_woo_client: Optional[WooClient] = None

def get_woo_client():
    global _woo_client
    if _woo_client is None:
        _woo_client = WooClient()
    return _woo_client


def get_products(status: Optional[str] = None, category: Optional[int] = None, search: Optional[str] = None, per_page: int = 10) -> str:
    """Get products from WooCommerce store with filtering options."""
    try:
        client = get_woo_client()
        params = {'per_page': min(per_page, 100)}

        if status:
            params['status'] = status
        if category:
            params['category'] = category
        if search:
            params['search'] = search

        products = client.get_products(**params)

        if not products:
            search_msg = f" for search term '{search}'" if search else ""
            return f"No products matched the query{search_msg}."

        search_msg = f" (searching for '{search}')" if search else ""
        result = f"found {len(products)} products{search_msg}:\n\n"

        for product in products:
            result += f"ID: {product['id']}\n"
            result += f"Name: {product['name']}\n"
            result += f"Status: {product['status']}\n"
            result += f"Price: {product['price']}\n"
            result += f"Stock Status: {product['stock_status']}\n"

            missing_content = []
            if not product.get('description').strip():
                missing_content.append("description")
            if not product.get('short_description').strip():
                missing_content.append("short description")

            if missing_content:
                result += f"Missing content: {', '.join(missing_content)}\n"

            result += "\n"

        return result
    except Exception as e:
        return f"Error fetching products: {e}"


def get_product_by_id(product_id: int) -> str:
    """Get detailed information about a specific product."""
    try:
        client = get_woo_client()
        product = client.get_product_by_id(product_id)
        # Format detailed product information
        result = f"Product Details (ID: {product['id']})\n"
        result += f"{'=' * 40}\n\n"
        result += f"Name: {product['name']}\n"
        result += f"Status: {product['status']}\n"
        result += f"Type: {product['type']}\n"
        result += f"Price: {product['price']}\n"
        result += f"Regular Price: {product['regular_price']}\n"
        result += f"Sale Price: {product['sale_price']}\n"
        result += f"Stock Status: {product['stock_status']}\n"
        result += f"Stock Quantity: {product.get('stock_quantity', 'N/A')}\n\n"

        result += f"Description:\n{product.get('description', 'No description')}\n\n"
        result += f"Short Description:\n{product.get('short_description', 'No short description')}\n\n"

        # SEO Meta information
        meta_data = product.get('meta_data', [])
        seo_title = next((item['value'] for item in meta_data if item['key'] == '_yoast_wpseo_title'), None)
        seo_desc = next((item['value'] for item in meta_data if item['key'] == '_yoast_wpseo_metadesc'), None)

        result += f"SEO Title: {seo_title or 'Not set'}\n"
        result += f"SEO Description: {seo_desc or 'Not set'}\n\n"

        # Categories
        if product.get('categories'):
            result += "Categories:\n"
            for cat in product['categories']:
                result += f"  - {cat['name']} (ID: {cat['id']})\n"

        return result

    except Exception as e:
        return f"Error fetching product: {str(e)}"


def create_product(
    name: str,
    description: str,
    short_description: str,
    regular_price: str,
    sale_price: Optional[str] = None,
    status: str = "draft",
    category_ids: Optional[List[int]] = None,
    meta_title: Optional[str] = None,
    meta_description: Optional[str] = None,
    focus_keyword: Optional[str] = None,
    stock_status: str = "instock",
    stock_quantity: Optional[int] = None
) -> str:
    """Create a new product in WooCommerce."""
    try:
        client = get_woo_client()
        
        # Build product data
        product_data = {
            'name': name,
            'type': 'simple',
            'description': description,
            'short_description': short_description,
            'regular_price': regular_price,
            'status': status,
            'stock_status': stock_status,
            'manage_stock': True if stock_quantity else False
        }
        
        if sale_price:
            product_data['sale_price'] = sale_price
            
        if stock_quantity:
            product_data['stock_quantity'] = stock_quantity
            
        if category_ids:
            product_data['categories'] = [{'id': cat_id} for cat_id in category_ids]
        
        # Add SEO metadata (RankMath focus)
        meta_data = []
        if meta_title:
            meta_data.append({
                'key': 'rank_math_title',
                'value': meta_title
            })
        if meta_description:
            meta_data.append({
                'key': 'rank_math_description',
                'value': meta_description
            })
        if focus_keyword:
            meta_data.append({
                'key': 'rank_math_focus_keyword',
                'value': focus_keyword
            })
            # Add content optimization hints for RankMath
            meta_data.extend([
                {
                    'key': 'rank_math_contentai_score',
                    'value': '1'  # Indicate content has been optimized
                }
            ])
        
        if meta_data:
            product_data['meta_data'] = meta_data
        
        # Create product
        created_product = client.create_product(product_data)
        
        result = f"✅ Successfully created product!\n\n"
        result += f"Product ID: {created_product['id']}\n"
        result += f"Name: {created_product['name']}\n"
        result += f"Status: {created_product['status']}\n"
        result += f"Price: {created_product['price']}\n"
        result += f"Stock Status: {created_product['stock_status']}\n\n"
        
        if meta_title:
            result += f"✅ SEO Title: {meta_title}\n"
        if meta_description:
            result += f"✅ SEO Description: {meta_description}\n"
            
        return result
        
    except Exception as e:
        return f"Error creating product: {str(e)}"


def update_product(
    product_id: int,
    description: Optional[str] = None,
    short_description: Optional[str] = None,
    meta_title: Optional[str] = None,
    meta_description: Optional[str] = None,
    focus_keyword: Optional[str] = None,
    price: Optional[str] = None,
    sale_price: Optional[str] = None,
    status: Optional[str] = None,
    category_ids: Optional[List[int]] = None
) -> str:
    """Update product information including descriptions and SEO metadata."""
    try:
        client = get_woo_client()
        update_data = {}

        if description:
            update_data['description'] = description

        if short_description:
            update_data['short_description'] = short_description
            
        if price:
            update_data['regular_price'] = price
            
        if sale_price:
            update_data['sale_price'] = sale_price
            
        if status:
            update_data['status'] = status
            
        if category_ids:
            update_data['categories'] = [{'id': cat_id} for cat_id in category_ids]

        meta_data = []
        if meta_title:
            meta_data.append({
                'key': 'rank_math_title',
                'value': meta_title
            })

        if meta_description:
            meta_data.append({
                'key': 'rank_math_description',
                'value': meta_description
            })

        if focus_keyword:
            meta_data.append({
                'key': 'rank_math_focus_keyword',
                'value': focus_keyword
            })

        if meta_data:
            update_data['meta_data'] = meta_data

        if not update_data:
            return "Error: No update data provided"

        # Perform update
        updated_product = client.update_product(product_id, update_data)

        result = f"Successfully updated product ID {product_id}:\n\n"

        if description:
            result += f"✅ Description updated\n"
        if short_description:
            result += f"✅ Short description updated\n"
        if meta_title:
            result += f"✅ SEO title updated\n"
        if meta_description:
            result += f"✅ SEO description updated\n"
        if price:
            result += f"✅ Price updated to {price}\n"
        if sale_price:
            result += f"✅ Sale price updated to {sale_price}\n"
        if status:
            result += f"✅ Status updated to {status}\n"
        if category_ids:
            result += f"✅ Categories updated to {category_ids}\n"

        result += f"\nProduct: {updated_product['name']}"

        return result
    except Exception as e:
        return f"Error updating product: {str(e)}"


def bulk_update_products(updates: List[Dict[str, Any]]) -> str:
    """Update multiple products at once."""
    try:
        client = get_woo_client()
        results = []
        errors = []

        for update in updates:
            try:
                if 'product_id' not in update:
                    errors.append("Missing product_id in update")
                    continue

                product_id = int(update['product_id'])
                update_data = {}

                # Extract update fields
                for field in ['description', 'short_description', 'price', 'sale_price', 'status']:
                    if field in update:
                        update_data[field] = update[field]

                # Handle SEO meta
                meta_data = []
                if 'meta_title' in update:
                    meta_data.append({
                        'key': '_yoast_wpseo_title',
                        'value': update['meta_title']
                    })

                if 'meta_description' in update:
                    meta_data.append({
                        'key': '_yoast_wpseo_metadesc',
                        'value': update['meta_description']
                    })

                if meta_data:
                    update_data['meta_data'] = meta_data

                if update_data:
                    updated_product = client.update_product(product_id, update_data)
                    results.append(f"✅ Updated product ID {product_id}: {updated_product['name']}")
                else:
                    errors.append(f"No update data for product ID {product_id}")

            except Exception as e:
                errors.append(f"Failed to update product ID {update.get('product_id', 'unknown')}: {str(e)}")

        # Generate summary
        result = f"Bulk Update Results\n"
        result += f"{'=' * 25}\n\n"
        result += f"Successfully updated: {len(results)}\n"
        result += f"Errors: {len(errors)}\n\n"

        if results:
            result += "Successful Updates:\n"
            for success in results:
                result += f"{success}\n"
            result += "\n"

        if errors:
            result += "Errors:\n"
            for error in errors:
                result += f"❌ {error}\n"

        return result

    except Exception as e:
        return f"Error in bulk update: {str(e)}"


def duplicate_product(product_id: int, new_name: Optional[str] = None) -> str:
    """Create a duplicate of an existing product."""
    try:
        client = get_woo_client()
        
        # Get original product
        original_product = client.get_product_by_id(product_id)
        
        # Create new product data
        new_product_data = {
            'name': new_name or f"{original_product['name']} (Copy)",
            'type': original_product['type'],
            'description': original_product.get('description', ''),
            'short_description': original_product.get('short_description', ''),
            'regular_price': original_product.get('regular_price', ''),
            'status': 'draft',  # Always create as draft
            'stock_status': original_product.get('stock_status', 'instock'),
            'manage_stock': original_product.get('manage_stock', False)
        }
        
        # Copy categories
        if original_product.get('categories'):
            new_product_data['categories'] = [
                {'id': cat['id']} for cat in original_product['categories']
            ]
        
        # Copy SEO metadata
        meta_data = original_product.get('meta_data', [])
        seo_meta = []
        for meta in meta_data:
            if meta['key'] in ['_yoast_wpseo_title', '_yoast_wpseo_metadesc']:
                seo_meta.append(meta)
        
        if seo_meta:
            new_product_data['meta_data'] = seo_meta
        
        # Create the duplicate
        created_product = client.create_product(new_product_data)
        
        result = f"✅ Successfully duplicated product!\n\n"
        result += f"Original Product ID: {product_id}\n"
        result += f"New Product ID: {created_product['id']}\n"
        result += f"Name: {created_product['name']}\n"
        result += f"Status: {created_product['status']} (draft)\n\n"
        result += f"You can now edit the duplicated product as needed."
        
        return result
        
    except Exception as e:
        return f"Error duplicating product: {str(e)}"


def create_product_with_arabic_template(
    name: str,
    description: str,
    short_description: str,
    regular_price: str,
    sale_price: Optional[str] = None,
    status: str = "draft",
    category_ids: Optional[List[int]] = None,
    stock_status: str = "instock",
    stock_quantity: Optional[int] = None,
    meta_title: Optional[str] = None,
    meta_description: Optional[str] = None,
    focus_keyword: Optional[str] = None,
    image_sources: Optional[List[str]] = None,
    resize_images: bool = True
) -> str:
    """
    Create a new product with provided descriptions and automatic image processing.
    New flow: 1) Create product with provided content, 2) Call resize tool, 3) Upload images, 4) Put everything in place
    
    Args:
        name: Product name
        description: Product description (provided)
        short_description: Product short description (provided)
        regular_price: Regular price
        sale_price: Optional sale price
        status: Product status (default: draft)
        category_ids: List of category IDs
        stock_status: Stock status (default: instock)
        stock_quantity: Stock quantity
        meta_title: SEO title (optional)
        meta_description: SEO description (optional)
        focus_keyword: Focus keyword (optional)
        image_sources: List of image sources (file paths or URLs)
        resize_images: Whether to resize images to square format
        
    Returns:
        String with creation result
    """
    try:
        # Step 1: Create the product with provided content
        client = get_woo_client()
        
        # Build product data
        product_data = {
            'name': name,
            'type': 'simple',
            'description': description,
            'short_description': short_description,
            'regular_price': regular_price,
            'status': status,
            'stock_status': stock_status,
            'manage_stock': True if stock_quantity else False
        }
        
        if sale_price:
            product_data['sale_price'] = sale_price
            
        if stock_quantity:
            product_data['stock_quantity'] = stock_quantity
            
        if category_ids:
            product_data['categories'] = [{'id': cat_id} for cat_id in category_ids]
        
        # Add SEO metadata (RankMath focus) if provided
        meta_data = []
        if meta_title:
            meta_data.append({
                'key': 'rank_math_title',
                'value': meta_title
            })
        if meta_description:
            meta_data.append({
                'key': 'rank_math_description',
                'value': meta_description
            })
        if focus_keyword:
            meta_data.append({
                'key': 'rank_math_focus_keyword',
                'value': focus_keyword
            })
            # Add content optimization hints for RankMath
            meta_data.extend([
                {
                    'key': 'rank_math_contentai_score',
                    'value': '1'  # Indicate content has been optimized
                }
            ])
        
        if meta_data:
            product_data['meta_data'] = meta_data
        
        # Create product
        created_product = client.create_product(product_data)
        product_id = created_product['id']
        
        # Step 2: Handle image uploads if provided
        image_result = None
        if image_sources and len(image_sources) > 0:
            try:
                # Import image management tools
                from .image_management import upload_resized_product_images
                
                # Upload images with optional resizing
                image_result = upload_resized_product_images(
                    image_sources=image_sources,
                    product_name=name,
                    resize_to_square=resize_images,
                    square_size=1080,
                    background_color="white",
                    quality=95
                )
                
                if image_result['success'] and image_result['uploaded_count'] > 0:
                    # Set images for the product
                    from .image_management import set_product_images
                    
                    uploaded_image_ids = [img['image_id'] for img in image_result['uploaded_images']]
                    featured_id = uploaded_image_ids[0] if uploaded_image_ids else None
                    
                    set_result = set_product_images(
                        product_id=product_id,
                        featured_image_id=featured_id,
                        gallery_image_ids=uploaded_image_ids
                    )
                    
                    image_result['set_result'] = set_result
                    
            except Exception as e:
                image_result = {
                    'success': False,
                    'error': f"Image processing failed: {str(e)}"
                }
        
        # Step 3: Generate comprehensive result
        result = f"🎉 **Product Created Successfully!**\n\n"
        result += f"**Product Details:**\n"
        result += f"• Product ID: {created_product['id']}\n"
        result += f"• Name: {created_product['name']}\n"
        result += f"• Status: {created_product['status']}\n"
        result += f"• Price: {created_product['price']}\n"
        result += f"• Stock Status: {created_product['stock_status']}\n\n"
        
        result += f"**Content Applied:**\n"
        result += f"✅ Description: Provided\n"
        result += f"✅ Short Description: Provided\n"
        if meta_title:
            result += f"✅ SEO Title: {meta_title}\n"
        if meta_description:
            result += f"✅ SEO Description: {meta_description}\n"
        if focus_keyword:
            result += f"✅ Focus Keyword: {focus_keyword}\n"
        
        # Add image results
        if image_result:
            result += f"\n**Image Processing Results:**\n"
            if image_result['success']:
                result += f"✅ Images Uploaded: {image_result['uploaded_count']}\n"
                if image_result.get('resized_count', 0) > 0:
                    result += f"✅ Images Resized: {image_result['resized_count']}\n"
                result += f"✅ Featured Image Set\n"
                result += f"✅ Gallery Images: {image_result['uploaded_count']}\n"
                if image_result['failed_count'] > 0:
                    result += f"⚠️ Failed Uploads: {image_result['failed_count']}\n"
            else:
                result += f"❌ Image Processing Failed: {image_result['error']}\n"
        elif image_sources:
            result += f"\n**Images:**\n"
            result += f"📷 {len(image_sources)} images provided but processing failed\n"
        
        result += f"\n🔗 **View Product:** Product ID {product_id} created successfully"
        
        return result
        
    except Exception as e:
        return f"Error creating product: {str(e)}"


def search_products(search_term: str, per_page: int = 20, include_description: bool = True) -> str:
    """Search for products by name, description, or SKU with detailed results."""
    try:
        client = get_woo_client()
        params = {
            'search': search_term,
            'per_page': min(per_page, 100)
        }
        
        products = client.get_products(**params)
        
        if not products:
            return f"No products found matching '{search_term}'."
        
        result = f"🔍 **Search Results for '{search_term}'**\n"
        result += f"Found {len(products)} products:\n\n"
        
        for product in products:
            result += f"**ID:** {product['id']}\n"
            result += f"**Name:** {product['name']}\n"
            result += f"**Status:** {product['status']}\n"
            result += f"**Price:** {product['price']}\n"
            result += f"**SKU:** {product.get('sku', 'N/A')}\n"
            result += f"**Stock Status:** {product['stock_status']}\n"
            
            # Show categories
            if product.get('categories'):
                cat_names = [cat['name'] for cat in product['categories']]
                result += f"**Categories:** {', '.join(cat_names)}\n"
            
            # Show short description if requested
            if include_description and product.get('short_description'):
                desc = product['short_description'].strip()
                if desc:
                    # Truncate long descriptions
                    if len(desc) > 150:
                        desc = desc[:150] + "..."
                    result += f"**Description:** {desc}\n"
            
            result += "\n"
        
        return result
        
    except Exception as e:
        return f"Error searching products: {str(e)}"


def get_categories(per_page: int = 50, search: Optional[str] = None) -> str:
    """Get product categories from WooCommerce store."""
    try:
        client = get_woo_client()
        params = {'per_page': min(per_page, 100)}
        
        if search:
            params['search'] = search
        
        categories = client.get_categories(**params)
        
        if not categories:
            search_msg = f" for search term '{search}'" if search else ""
            return f"No categories found{search_msg}."
        
        search_msg = f" (searching for '{search}')" if search else ""
        result = f"Found {len(categories)} categories{search_msg}:\n\n"
        
        for category in categories:
            result += f"ID: {category['id']}\n"
            result += f"Name: {category['name']}\n"
            result += f"Slug: {category['slug']}\n"
            result += f"Description: {category.get('description', 'No description')}\n"
            result += f"Count: {category.get('count', 0)} products\n"
            result += f"Parent: {category.get('parent', 0)}\n"
            result += f"Display: {category.get('display', 'default')}\n"
            result += f"Image: {category.get('image', {}).get('src', 'No image')}\n"
            result += "\n"
        
        return result
        
    except Exception as e:
        return f"Error fetching categories: {str(e)}"
