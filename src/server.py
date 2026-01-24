"""
WooCommerce MCP Server - Organized Version
"""
from mcp.server.fastmcp import FastMCP

# Import organized modules
from tools.product_management import (
    get_products, get_product_by_id, create_product, update_product, 
    bulk_update_products, duplicate_product, search_products,
    set_product_attributes, delete_product
)
from tools.variation_management import (
    get_variations, get_variation_by_id, update_variation, delete_variation,
    create_variations_with_correct_pricing, create_laptop_variations_example,
    create_dell_variations_example, debug_product_attributes, test_variation_creation
)
# Note: interactive_product_creation.py was deleted
from tools.analytics_tools import (
    analyze_products, audit_product_images, get_sales_analytics,
    inventory_alerts, performance_dashboard
)
from tools.order_management import (
    get_orders, get_order_by_id, create_order, update_order, delete_order
)
from tools.customer_management import (
    get_customers, get_customer_by_id, create_customer, update_customer
)
from tools.category_management import (
    get_categories, create_category, update_category, delete_category
)
from tools.image_management import (
    upload_product_images, set_product_images, upload_and_set_product_images,
    get_media_library, optimize_product_images, bulk_upload_media
)
from tools.seo_optimization import (
    optimize_content_for_focus_keyword, generate_seo_optimized_content,
    update_product_seo_score, bulk_optimize_products_seo, analyze_product_rankmath_score
)
from prompts.content_generation import (
    generate_product_description_prompt, generate_short_description_prompt,
    generate_seo_metadata_prompt, analyze_store_prompt, bulk_generate_seo_prompt
)
from resources.store_resources import (
    store_stats, product_catalog, content_audit, performance_metrics
)

# Initialize MCP server
mcp = FastMCP("WooCommerce MCP Server")

# ============================================================================
# PRODUCT MANAGEMENT TOOLS
# ============================================================================

@mcp.tool()
def get_products_tool(status: str = None, category: int = None, search: str = None, per_page: int = 10) -> str:
    """Get products from WooCommerce store with filtering options.
    
    Args:
        status: Filter by product status (publish, draft, private, pending)
        category: Filter by category ID
        search: Search for products by name, description, or SKU
        per_page: Number of products to return (max 100)
    """
    return get_products(status, category, search, per_page)

@mcp.tool()
def search_products_tool(search_term: str, per_page: int = 20, include_description: bool = True) -> str:
    """Search for products by name, description, or SKU with detailed results.
    
    Args:
        search_term: The term to search for in product names, descriptions, and SKUs
        per_page: Number of products to return (max 100)
        include_description: Whether to include product descriptions in results
    """
    return search_products(search_term, per_page, include_description)

@mcp.tool()
def get_categories_tool(per_page: int = 50, search: str = None) -> str:
    """Get product categories from WooCommerce store.
    
    Args:
        per_page: Number of categories to return (max 100)
        search: Search for categories by name or description
    """
    return get_categories(per_page, search)

@mcp.tool()
def create_category_tool(
    name: str,
    description: str = None,
    parent: int = 0,
    image_id: int = None
) -> str:
    """Create a new product category."""
    return create_category(name, description, parent, image_id)

@mcp.tool()
def update_category_tool(
    category_id: int,
    name: str = None,
    description: str = None,
    parent: int = None,
    image_id: int = None
) -> str:
    """Update an existing category. Only provide fields to update."""
    return update_category(category_id, name, description, parent, image_id)

@mcp.tool()
def delete_category_tool(category_id: int) -> str:
    """Delete a category."""
    return delete_category(category_id)

@mcp.tool()
def get_product_by_id_tool(product_id: int) -> str:
    """Get detailed information about a specific product."""
    return get_product_by_id(product_id)


@mcp.tool()
def update_product_tool(
    product_id: int,
    description: str = None,
    short_description: str = None,
    meta_title: str = None,
    meta_description: str = None,
    focus_keyword: str = None,
    price: str = None,
    sale_price: str = None,
    status: str = None,
    category_ids: list = None,
    name: str = None,
    stock_status: str = None
) -> str:
    """Update product information including descriptions, SEO metadata, categories, name, and stock status."""
    return update_product(
        product_id, description, short_description, meta_title,
        meta_description, focus_keyword, price, sale_price, status, category_ids, name, stock_status
    )

@mcp.tool()
def set_product_attributes_tool(product_id: int, attributes: list) -> str:
    """Set attributes for a product (e.g., for Variable products).
    
    Args:
        product_id: Product ID
        attributes: List of attributes. Each attribute dict should look like:
            {
                "name": "Size",
                "position": 0,
                "visible": True,
                "variation": True,
                "options": ["S", "M", "L"]
            }
    """
    return set_product_attributes(product_id, attributes)

@mcp.tool()
def bulk_update_products_tool(updates: list) -> str:
    """Update multiple products at once."""
    return bulk_update_products(updates)

@mcp.tool()
def duplicate_product_tool(product_id: int, new_name: str = None) -> str:
    """Create a duplicate of an existing product."""
    return duplicate_product(product_id, new_name)

@mcp.tool()
def delete_product_tool(product_id: int, force: bool = False) -> str:
    """Delete a product."""
    return delete_product(product_id, force)

@mcp.tool()
def create_product_tool(
    name: str,
    description: str,
    short_description: str,
    regular_price: str,
    sale_price: str = None,
    status: str = "draft",
    category_ids: list = None,
    stock_status: str = "instock",
    stock_quantity: int = None,
    meta_title: str = None,
    meta_description: str = None,
    focus_keyword: str = None,
    image_sources: list = None,
    resize_images: bool = True,
    type: str = "simple",
    attributes: list = None
) -> str:
    """Create a new product with provided details. Supports Simple and Variable products."""
    return create_product(
        name, description, short_description, regular_price, sale_price, status,
        category_ids, stock_status, stock_quantity, meta_title, meta_description,
        focus_keyword, image_sources, resize_images, type, attributes
    )

# Removed: create_product_interactive_tool - replaced by create_product_tool

# ============================================================================
# PRODUCT VARIATION MANAGEMENT TOOLS
# ============================================================================

@mcp.tool()
def get_variations_tool(product_id: int, per_page: int = 10) -> str:
    """Get all variations for a specific product."""
    return get_variations(product_id, per_page)

@mcp.tool()
def get_variation_by_id_tool(product_id: int, variation_id: int) -> str:
    """Get detailed information about a specific variation."""
    return get_variation_by_id(product_id, variation_id)

@mcp.tool()
def update_variation_tool(
    product_id: int,
    variation_id: int,
    regular_price: str = None,
    sale_price: str = None,
    sku: str = None,
    stock_status: str = None,
    stock_quantity: int = None,
    manage_stock: bool = None,
    weight: str = None,
    description: str = None,
    attributes: list = None
) -> str:
    """Update an existing variation."""
    return update_variation(
        product_id, variation_id, regular_price, sale_price, sku,
        stock_status, stock_quantity, manage_stock, weight, description, attributes
    )

@mcp.tool()
def delete_variation_tool(product_id: int, variation_id: int) -> str:
    """Delete a variation."""
    return delete_variation(product_id, variation_id)

@mcp.tool()
def create_variations_with_correct_pricing_tool(
    product_id: int,
    attribute_combinations: list,
    base_price: str,
    pricing_rules: dict,
    sku_prefix: str = None,
    stock_status: str = "instock",
    stock_quantity: int = None
) -> str:
    """Create multiple variations with correct WooCommerce API format and pricing."""
    return create_variations_with_correct_pricing(
        product_id, attribute_combinations, base_price, pricing_rules,
        sku_prefix, stock_status, stock_quantity
    )

@mcp.tool()
def create_laptop_variations_example_tool(
    product_id: int,
    base_price: str = "2000"
) -> str:
    """Create laptop variations with RAM and Storage options based on the variations file."""
    return create_laptop_variations_example(product_id, base_price)

@mcp.tool()
def create_dell_variations_example_tool(
    product_id: int,
    base_price: str = "16500"
) -> str:
    """Create Dell Precision 5550 variations with Arabic attributes."""
    return create_dell_variations_example(product_id, base_price)

@mcp.tool()
def debug_product_attributes_tool(product_id: int) -> str:
    """Debug function to show product attributes and help troubleshoot variation creation."""
    return debug_product_attributes(product_id)

@mcp.tool()
def test_variation_creation_tool(product_id: int) -> str:
    """Test function to debug variation creation with detailed API call information."""
    return test_variation_creation(product_id)

# Note: get_categories_list_tool and validate_product_data_tool removed as interactive_product_creation.py was deleted

# Removed: create_product_with_validation_tool - replaced by create_product_with_arabic_template_tool

# ============================================================================
# ORDER MANAGEMENT TOOLS
# ============================================================================

@mcp.tool()
def get_orders_tool(status: str = None, customer: int = None, per_page: int = 10) -> str:
    """Get orders from WooCommerce store with filtering options."""
    return get_orders(status, customer, per_page)

@mcp.tool()
def get_order_tool(order_id: int) -> str:
    """Get detailed information about a specific order."""
    return get_order_by_id(order_id)

@mcp.tool()
def create_order_tool(
    payment_method: str = "bacs",
    payment_method_title: str = "Direct Bank Transfer",
    set_paid: bool = False,
    billing: dict = None,
    shipping: dict = None,
    line_items: list = None,
    status: str = "pending"
) -> str:
    """Create a new order programmatically."""
    return create_order(payment_method, payment_method_title, set_paid, billing, shipping, line_items, status)

@mcp.tool()
def update_order_tool(
    order_id: int,
    status: str = None,
    note: str = None
) -> str:
    """Update an order's status or add a note."""
    return update_order(order_id, status, note)

@mcp.tool()
def delete_order_tool(order_id: int) -> str:
    """Delete an order."""
    return delete_order(order_id)

# ============================================================================
# CUSTOMER MANAGEMENT TOOLS
# ============================================================================

@mcp.tool()
def get_customers_tool(search: str = None, role: str = "all", per_page: int = 10) -> str:
    """Get customers from WooCommerce store with search and filtering."""
    return get_customers(search, role, per_page)

@mcp.tool()
def get_customer_tool(customer_id: int) -> str:
    """Get detailed profile for a specific customer."""
    return get_customer_by_id(customer_id)

@mcp.tool()
def create_customer_tool(
    email: str,
    first_name: str,
    last_name: str,
    username: str,
    password: str = None,
    billing: dict = None,
    shipping: dict = None
) -> str:
    """Register a new customer."""
    return create_customer(email, first_name, last_name, username, password, billing, shipping)

@mcp.tool()
def update_customer_tool(
    customer_id: int,
    email: str = None,
    first_name: str = None,
    last_name: str = None,
    billing: dict = None,
    shipping: dict = None
) -> str:
    """Update customer information."""
    return update_customer(customer_id, email, first_name, last_name, billing, shipping)

# ============================================================================
# MEDIA MANAGEMENT TOOLS (Consolidated in Image Management Section)
# ============================================================================

# ============================================================================
# ANALYTICS TOOLS
# ============================================================================

@mcp.tool()
def analyze_products_tool(per_page: int = 50) -> str:
    """Analyze products to identify missing content and SEO issues."""
    return analyze_products(per_page)

@mcp.tool()
def audit_product_images_tool(product_id: int) -> str:
    """Audit product images for SEO issues and accessibility."""
    return audit_product_images(product_id)

@mcp.tool()
def get_sales_analytics_tool(days: int = 30) -> str:
    """Get sales analytics and performance metrics."""
    return get_sales_analytics(days)

@mcp.tool()
def inventory_alerts_tool(threshold: int = 10) -> str:
    """Check inventory levels and provide low stock alerts."""
    return inventory_alerts(threshold)

@mcp.tool()
def performance_dashboard_tool() -> str:
    """Generate a comprehensive performance dashboard."""
    return performance_dashboard()

# ============================================================================
# CONTENT GENERATION PROMPTS
# ============================================================================

@mcp.prompt()
def generate_product_description_prompt_tool(
    product_name: str,
    product_type: str = "laptop",
    specifications: dict = None,
    target_audience: str = "professionals"
) -> str:
    """Generate a prompt for creating detailed product descriptions."""
    return generate_product_description_prompt(product_name, product_type, specifications, target_audience)

@mcp.prompt()
def generate_short_description_prompt_tool(
    product_name: str,
    key_specs: list = None
) -> str:
    """Generate a prompt for creating short product descriptions."""
    return generate_short_description_prompt(product_name, key_specs)

@mcp.prompt()
def generate_seo_metadata_prompt_tool(
    product_name: str,
    product_type: str,
    key_features: list,
    target_keywords: list
) -> str:
    """Generate a prompt for creating SEO metadata."""
    return generate_seo_metadata_prompt(product_name, product_type, key_features, target_keywords)

@mcp.prompt()
def analyze_store_prompt_tool(include_products: bool = True, max_products: int = 50) -> str:
    """Generate a comprehensive store analysis prompt for AI consultation."""
    return analyze_store_prompt(include_products, max_products)

@mcp.prompt()
def bulk_generate_seo_prompt_tool(category_id: int = None, limit: int = 20) -> str:
    """Generate SEO metadata for products missing SEO data."""
    return bulk_generate_seo_prompt(category_id, limit)

# ============================================================================
# STORE RESOURCES
# ============================================================================

@mcp.resource("woo://store/stats")
def store_stats_resource() -> str:
    """Get comprehensive store statistics and optimization insights."""
    return store_stats()

@mcp.resource("woo://store/catalog")
def product_catalog_resource() -> str:
    """Get a comprehensive product catalog overview."""
    return product_catalog()

@mcp.resource("woo://store/audit")
def content_audit_resource() -> str:
    """Perform a comprehensive content audit of the store."""
    return content_audit()

@mcp.resource("woo://store/metrics")
def performance_metrics_resource() -> str:
    """Get store performance metrics and KPIs."""
    return performance_metrics()

# ============================================================================
# SEO OPTIMIZATION TOOLS
# ============================================================================

@mcp.tool()
def optimize_content_for_focus_keyword_tool(
    content: str, 
    focus_keyword: str, 
    title: str = "", 
    meta_description: str = "", 
    url_slug: str = ""
) -> str:
    """Analyze and optimize content for focus keyword based on RankMath 100/100 scoring system."""
    result = optimize_content_for_focus_keyword(content, focus_keyword, title, meta_description, url_slug)
    
    if "error" in result:
        return f"❌ Error: {result['error']}"
    
    # Format the comprehensive analysis result
    output = f"🎯 **RankMath SEO Analysis for '{focus_keyword}'**\n"
    output += "Based on official RankMath 100/100 scoring system\n\n"
    
    # Overall Score
    overall_score = result['overall_score']
    score_emoji = "🏆" if overall_score >= 90 else "🎯" if overall_score >= 70 else "⚠️" if overall_score >= 50 else "❌"
    output += f"{score_emoji} **Overall SEO Score: {overall_score}/100**\n\n"
    
    # Detailed Scores
    output += "📊 **Detailed Scores:**\n"
    output += f"• Basic SEO: {result['basic_seo_score']}/100\n"
    output += f"• Additional SEO: {result['additional_seo_score']}/100\n"
    output += f"• Title Readability: {result['title_readability_score']}/100\n"
    output += f"• Content Readability: {result['content_readability_score']}/100\n\n"
    
    # Content Analysis
    output += f"📝 **Content Analysis:**\n"
    output += f"• Content Length: {result['content_length']} characters\n"
    output += f"• Word Count: {result['word_count']} words\n"
    output += f"• Keyword Count: {result['keyword_count']}\n"
    output += f"• Keyword Density: {result['keyword_density']}%\n\n"
    
    # Basic SEO Tests
    output += "🔍 **Basic SEO Tests:**\n"
    for check, passed in result['basic_seo'].items():
        status = "✅" if passed else "❌"
        check_name = check.replace('_', ' ').replace('focus keyword', 'focus keyword').title()
        output += f"• {status} {check_name}\n"
    
    # Additional SEO Tests
    output += "\n📈 **Additional SEO Tests:**\n"
    for check, passed in result['additional_seo'].items():
        status = "✅" if passed else "❌"
        check_name = check.replace('_', ' ').title()
        output += f"• {status} {check_name}\n"
    
    # Title Readability Tests
    if result['title_readability']:
        output += "\n📖 **Title Readability Tests:**\n"
        for check, passed in result['title_readability'].items():
            status = "✅" if passed else "❌"
            check_name = check.replace('_', ' ').title()
            output += f"• {status} {check_name}\n"
    
    # Content Readability Tests
    output += "\n📚 **Content Readability Tests:**\n"
    for check, passed in result['content_readability'].items():
        status = "✅" if passed else "❌"
        check_name = check.replace('_', ' ').title()
        output += f"• {status} {check_name}\n"
    
    # Suggestions
    if result['suggestions']:
        output += "\n💡 **Optimization Suggestions:**\n"
        for suggestion in result['suggestions']:
            output += f"• {suggestion}\n"
    
    # RankMath Best Practices
    output += "\n🏆 **RankMath Best Practices:**\n"
    output += "• Focus keyword should appear in title, description, URL, and content\n"
    output += "• Keyword density should be 0.5-2.5%\n"
    output += "• Content should be 600+ words for best results\n"
    output += "• Add headings, media, and internal/external links\n"
    output += "• Keep paragraphs under 120 words\n"
    output += "• Use 4+ images/videos for 100% media score\n"
    
    return output

@mcp.tool()
def generate_seo_optimized_content_tool(
    name: str,
    description: str,
    focus_keyword: str,
    short_description: str = None
) -> str:
    """Generate SEO-optimized content suggestions for a product."""
    product_data = {
        "name": name,
        "description": description,
        "short_description": short_description or "",
        "focus_keyword": focus_keyword
    }
    
    result = generate_seo_optimized_content(product_data)
    
    if "error" in result:
        return f"❌ Error: {result['error']}"
    
    output = f"🎯 **SEO Optimization Suggestions for '{focus_keyword}'**\n\n"
    
    if result.get("optimized_title"):
        output += f"📝 **Optimized Title:**\n{result['optimized_title']}\n\n"
    
    if result.get("optimized_meta_description"):
        output += f"📄 **Optimized Meta Description:**\n{result['optimized_meta_description']}\n\n"
    
    if result.get("content_analysis"):
        analysis = result["content_analysis"]
        output += f"📊 **Content Analysis:**\n"
        output += f"• Optimization Score: {analysis.get('optimization_score', 0)}/100\n"
        output += f"• Keyword Density: {analysis.get('keyword_density', 0)}%\n\n"
        
        if analysis.get("suggestions"):
            output += "💡 **Content Suggestions:**\n"
            for suggestion in analysis["suggestions"]:
                output += f"• {suggestion}\n"
            output += "\n"
    
    if result.get("recommendations"):
        output += "🎯 **General Recommendations:**\n"
        for rec in result["recommendations"]:
            output += f"• {rec}\n"
    
    return output

@mcp.tool()
def update_product_seo_score_tool(product_id: int) -> str:
    """Trigger RankMath to recalculate SEO score for a product."""
    return update_product_seo_score(product_id)

@mcp.tool()
def bulk_optimize_products_seo_tool(product_ids: list) -> str:
    """Bulk optimize SEO for multiple products."""
    return bulk_optimize_products_seo(product_ids)

@mcp.tool()
def analyze_product_rankmath_score_tool(product_id: int) -> str:
    """Analyze a single product using RankMath's 100/100 scoring system."""
    result = analyze_product_rankmath_score(product_id)
    
    if "error" in result:
        return f"❌ Error: {result['error']}"
    
    # Format the comprehensive analysis
    output = f"🎯 **RankMath SEO Analysis - {result['product_name']}**\n"
    output += f"Product ID: {result['product_id']}\n"
    output += f"Focus Keyword: {result['focus_keyword']}\n\n"
    
    # Overall Score
    overall_score = result['overall_score']
    score_emoji = "🏆" if overall_score >= 90 else "🎯" if overall_score >= 70 else "⚠️" if overall_score >= 50 else "❌"
    output += f"{score_emoji} **Overall SEO Score: {overall_score}/100 ({result['score_grade']})**\n"
    output += f"Improvement Potential: {result['improvement_potential']} points\n\n"
    
    # Detailed Scores
    output += "📊 **Detailed Scores:**\n"
    output += f"• Basic SEO: {result['basic_seo_score']}/100\n"
    output += f"• Additional SEO: {result['additional_seo_score']}/100\n"
    output += f"• Title Readability: {result['title_readability_score']}/100\n"
    output += f"• Content Readability: {result['content_readability_score']}/100\n\n"
    
    # Content Analysis
    output += f"📝 **Content Analysis:**\n"
    output += f"• Word Count: {result['word_count']} words\n"
    output += f"• Keyword Count: {result['keyword_count']}\n"
    output += f"• Keyword Density: {result['keyword_density']}%\n\n"
    
    # SEO Title and Description
    output += f"📄 **Current SEO Elements:**\n"
    output += f"• SEO Title: {result['seo_title']}\n"
    output += f"• SEO Description: {result['seo_description']}\n"
    output += f"• URL Slug: {result['product_slug']}\n\n"
    
    # Basic SEO Tests
    output += "🔍 **Basic SEO Tests:**\n"
    for check, passed in result['basic_seo'].items():
        status = "✅" if passed else "❌"
        check_name = check.replace('_', ' ').title()
        output += f"• {status} {check_name}\n"
    
    # Additional SEO Tests
    output += "\n📈 **Additional SEO Tests:**\n"
    for check, passed in result['additional_seo'].items():
        status = "✅" if passed else "❌"
        check_name = check.replace('_', ' ').title()
        output += f"• {status} {check_name}\n"
    
    # Title Readability Tests
    if result['title_readability']:
        output += "\n📖 **Title Readability Tests:**\n"
        for check, passed in result['title_readability'].items():
            status = "✅" if passed else "❌"
            check_name = check.replace('_', ' ').title()
            output += f"• {status} {check_name}\n"
    
    # Content Readability Tests
    output += "\n📚 **Content Readability Tests:**\n"
    for check, passed in result['content_readability'].items():
        status = "✅" if passed else "❌"
        check_name = check.replace('_', ' ').title()
        output += f"• {status} {check_name}\n"
    
    # Suggestions
    if result['suggestions']:
        output += "\n💡 **Optimization Suggestions:**\n"
        for suggestion in result['suggestions']:
            output += f"• {suggestion}\n"
    
    return output

# ============================================================================
# IMAGE MANAGEMENT TOOLS
# ============================================================================

@mcp.tool()
def upload_product_images_tool(
    image_sources: list,
    product_name: str = None,
    alt_text_template: str = None
) -> str:
    """Upload multiple images for a product."""
    result = upload_product_images(image_sources, product_name, alt_text_template)
    
    if not result['success']:
        return f"❌ Error: {result['error']}"
    
    output = f"📷 **Image Upload Results**\n\n"
    output += f"✅ Successfully uploaded: {result['uploaded_count']} images\n"
    output += f"❌ Failed uploads: {result['failed_count']} images\n\n"
    
    if result['uploaded_images']:
        output += "**Uploaded Images:**\n"
        for img in result['uploaded_images']:
            output += f"• ID {img['image_id']}: {img['title']}\n"
            output += f"  URL: {img['url']}\n"
            output += f"  Source: {img['source']}\n\n"
    
    if result['failed_uploads']:
        output += "**Failed Uploads:**\n"
        for failed in result['failed_uploads']:
            output += f"• {failed['source']}: {failed['error']}\n"
    
    return output

@mcp.tool()
def set_product_images_tool(
    product_id: int,
    featured_image_id: int = None,
    gallery_image_ids: list = None
) -> str:
    """Set featured image and gallery for a product."""
    result = set_product_images(product_id, featured_image_id, gallery_image_ids)
    
    if not result['success']:
        return f"❌ Error: {result['error']}"
    
    output = f"🖼️ **Product Images Set**\n\n"
    output += f"Product ID: {product_id}\n\n"
    
    results = result['results']
    
    if 'featured_image' in results:
        feat_result = results['featured_image']
        if feat_result['success']:
            output += f"✅ Featured Image: ID {feat_result['image_id']}\n"
        else:
            output += f"❌ Featured Image Error: {feat_result['error']}\n"
    
    if 'gallery' in results:
        gallery_result = results['gallery']
        if gallery_result['success']:
            output += f"✅ Gallery: {gallery_result['count']} images\n"
            output += f"Image IDs: {', '.join(map(str, gallery_result['image_ids']))}\n"
        else:
            output += f"❌ Gallery Error: {gallery_result['error']}\n"
    
    return output

@mcp.tool()
def upload_and_set_product_images_tool(
    product_id: int,
    image_sources: list,
    product_name: str = None,
    set_as_featured: bool = True,
    set_as_gallery: bool = True
) -> str:
    """Upload images and set them for a product in one operation."""
    result = upload_and_set_product_images(
        product_id, image_sources, product_name, set_as_featured, set_as_gallery
    )
    
    if not result['success']:
        return f"❌ Error: {result['error']}"
    
    output = f"🎉 **Complete Image Setup for Product {product_id}**\n\n"
    
    # Upload results
    upload_result = result['upload_result']
    output += f"**Upload Results:**\n"
    output += f"✅ Images Uploaded: {upload_result['uploaded_count']}\n"
    output += f"❌ Failed Uploads: {upload_result['failed_count']}\n\n"
    
    # Set results
    set_result = result['set_result']
    if set_result['success']:
        set_results = set_result['results']
        if 'featured_image' in set_results and set_results['featured_image']['success']:
            output += f"✅ Featured Image Set\n"
        if 'gallery' in set_results and set_results['gallery']['success']:
            output += f"✅ Gallery Set ({set_results['gallery']['count']} images)\n"
    
    # Summary
    summary = result['summary']
    output += f"\n**Summary:**\n"
    output += f"• Total Images Processed: {summary['images_uploaded'] + summary['images_failed']}\n"
    output += f"• Featured Image: {'✅ Set' if summary['featured_image_set'] else '❌ Not Set'}\n"
    output += f"• Gallery Images: {summary['total_images_in_gallery']}\n"
    
    return output

@mcp.tool()
def get_media_library_tool(per_page: int = 20, media_type: str = "image") -> str:
    """Get media library contents."""
    result = get_media_library(per_page, media_type)
    
    if not result['success']:
        return f"❌ Error: {result['error']}"
    
    output = f"📚 **Media Library**\n\n"
    output += f"Media Count: {result['media_count']}\n"
    output += f"Media Type: {media_type}\n\n"
    
    if result['media_items']:
        output += "**Recent Media Items:**\n"
        for item in result['media_items'][:10]:  # Show first 10
            output += f"• ID {item['id']}: {item['title']}\n"
            output += f"  Type: {item['media_type']}\n"
            output += f"  URL: {item['url']}\n"
            if item['alt_text']:
                output += f"  Alt Text: {item['alt_text']}\n"
            output += "\n"
        
        if len(result['media_items']) > 10:
            output += f"... and {len(result['media_items']) - 10} more items\n"
    
    return output

@mcp.tool()
def optimize_product_images_tool(product_id: int, compress_quality: int = 85) -> str:
    """Optimize product images for better performance."""
    result = optimize_product_images(product_id, compress_quality)
    
    if not result['success']:
        return f"❌ Error: {result['error']}"
    
    output = f"⚡ **Image Optimization Results**\n\n"
    output += f"Product ID: {product_id}\n"
    output += f"Images Processed: {result['images_processed']}\n"
    output += f"Compression Quality: {result['compression_quality']}%\n"
    output += f"Status: {result['message']}\n"
    
    if 'note' in result:
        output += f"\nNote: {result['note']}\n"
    
    return output

@mcp.tool()
def bulk_upload_media_tool(file_paths: list, alt_text_template: str = None) -> str:
    """Bulk upload multiple media files."""
    result = bulk_upload_media(file_paths, alt_text_template)
    
    if not result['success']:
        return f"❌ Error: {result['error']}"
    
    output = f"📦 **Bulk Media Upload Results**\n\n"
    output += f"✅ Successfully uploaded: {result['uploaded_count']} files\n"
    output += f"❌ Failed uploads: {result['failed_count']} files\n\n"
    
    if result['uploaded_files']:
        output += "**Uploaded Files:**\n"
        for file_info in result['uploaded_files']:
            output += f"• ID {file_info['image_id']}: {file_info['title']}\n"
            output += f"  File: {file_info['file_path']}\n\n"
    
    if result['failed_uploads']:
        output += "**Failed Uploads:**\n"
        for failed in result['failed_uploads']:
            output += f"• {failed['file_path']}: {failed['error']}\n"
    
    return output

# ============================================================================
# MAIN SERVER FUNCTION
# ============================================================================

def main():
    """Run the MCP server."""
    mcp.run()

if __name__ == "__main__":
    main()
