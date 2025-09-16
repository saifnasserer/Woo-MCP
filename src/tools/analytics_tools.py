"""
Analytics and Analysis Tools for WooCommerce MCP Server
"""
from typing import Optional, Dict, Any, List
from woo_client import WooClient

_woo_client: Optional[WooClient] = None

def get_woo_client():
    global _woo_client
    if _woo_client is None:
        _woo_client = WooClient()
    return _woo_client


def analyze_products(per_page: int = 50) -> str:
    """Analyze products to identify missing content and SEO issues."""
    try:
        client = get_woo_client()
        params = {'per_page': min(per_page, 100)}

        products = client.get_products(**params)

        if not products:
            return "No products found to analyze."

        missing_description = []
        missing_short_description = []
        missing_seo = []

        for product in products:
            product_info = {
                'id': product['id'],
                'name': product['name'],
                'status': product['status']
            }

            # Check descriptions
            if not product.get('description', '').strip():
                missing_description.append(product_info)

            if not product.get('short_description', '').strip():
                missing_short_description.append(product_info)

            # Check SEO meta
            meta_data = product.get('meta_data', [])
            seo_title = next((item['value'] for item in meta_data if item['key'] == '_yoast_wpseo_title'), None)
            seo_desc = next((item['value'] for item in meta_data if item['key'] == '_yoast_wpseo_metadesc'), None)

            if not seo_title or not seo_desc:
                missing_seo.append(product_info)

        result = "Products Analysis:\n\n"
        result += f"{'='*30}\n\n"
        result += f"Analyzed {len(products)} products\n\n"
        result += f"📝 Missing Descriptions: {len(missing_description)}\n"

        if missing_description:
            for product in missing_description[:10]:
                result += f"  - ID {product['id']}: {product['name']}\n"
            if len(missing_description) > 10:
                result += f"  ... and {len(missing_description) - 10} more\n"

        result += f"\n📄 Missing Short Descriptions: {len(missing_short_description)}\n"

        if missing_short_description:
            for product in missing_short_description[:10]:
                result += f"  - ID {product['id']}: {product['name']}\n"
            if len(missing_short_description) > 10:
                result += f"  ... and {len(missing_short_description) - 10} more\n"

        result += f"\n🔍 Missing SEO Data: {len(missing_seo)}\n"
        if missing_seo:
            for product in missing_seo[:10]:
                result += f"  - ID {product['id']}: {product['name']}\n"
            if len(missing_seo) > 10:
                result += f"  ... and {len(missing_seo) - 10} more\n"

        return result

    except Exception as e:
        return f"Error analyzing products: {str(e)}"


def audit_product_images(product_id: int) -> str:
    """Audit product images for SEO issues and accessibility."""
    try:
        client = get_woo_client()
        product = client.get_product_by_id(product_id)

        if not product:
            return f"❌ Product {product_id} not found"

        product_name = product.get('name', 'Unknown Product')
        images = product.get('images', [])

        # Initialize audit results
        issues = []
        suggestions = []
        good_practices = []

        # Check if product has images
        if not images:
            issues.append("❌ No product images found")
            suggestions.append(f"Add at least 1-3 high-quality images for '{product_name}'")
            return f"\n🖼️ Image SEO Audit for: {product_name}\n" + "=" * 50 + f"\n\n❌ Critical Issue: No images found!\n\nSuggestions:\n• {suggestions[0]}\n• Images improve conversion rates by 30-40%\n• Add main product image, detail shots, and lifestyle images"

        # Audit each image
        for i, image in enumerate(images):
            image_num = i + 1
            alt_text = image.get('alt', '').strip()
            image_name = image.get('name', '').strip()

            # Check alt text
            if not alt_text:
                issues.append(f"❌ Image {image_num} missing alt text")
                suggestions.append(f"Add alt text: '{product_name} - product view {image_num}'")
            elif len(alt_text) < 10:
                issues.append(f"⚠️ Image {image_num} alt text too short: '{alt_text}'")
                suggestions.append(f"Expand alt text to be more descriptive (10+ characters)")
            elif alt_text.lower() == product_name.lower():
                issues.append(f"⚠️ Image {image_num} alt text is just product name")
                suggestions.append(f"Make alt text more descriptive: '{product_name} - [describe what's shown]'")
            else:
                good_practices.append(f"✅ Image {image_num} has good alt text")

            # Check image name/title
            if not image_name or image_name.lower() in ['image', 'img', 'photo', 'picture']:
                issues.append(f"⚠️ Image {image_num} has generic or missing name")
                suggestions.append(f"Use descriptive filename: '{product_name.lower().replace(' ', '-')}-{image_num}'")

        # Generate summary
        total_images = len(images)
        total_issues = len(issues)

        # Build report
        report = f"\n🖼️ Image SEO Audit for: {product_name}\n"
        report += "=" * 50 + "\n\n"
        report += f"📊 Summary:\n"
        report += f"  • Total Images: {total_images}\n"
        report += f"  • Issues Found: {total_issues}\n"
        report += f"  • Good Practices: {len(good_practices)}\n\n"

        if issues:
            report += "❌ Issues Found:\n"
            for issue in issues:
                report += f"  • {issue}\n"
            report += "\n"

        if suggestions:
            report += "💡 Suggestions:\n"
            for suggestion in suggestions:
                report += f"  • {suggestion}\n"
            report += "\n"

        if good_practices:
            report += "✅ Good Practices:\n"
            for practice in good_practices:
                report += f"  • {practice}\n"
            report += "\n"

        # SEO tips
        report += "🎯 SEO Best Practices:\n"
        report += "  • Alt text should describe what's in the image\n"
        report += "  • Include product name + descriptive details\n"
        report += "  • Keep alt text under 125 characters\n"
        report += "  • Use keywords naturally, don't stuff\n"
        report += "  • Consider image file size for page speed\n"

        return report

    except Exception as e:
        return f"Error auditing product images: {str(e)}"


def get_sales_analytics(days: int = 30) -> str:
    """Get sales analytics and performance metrics."""
    try:
        client = get_woo_client()
        
        # Get recent orders (this would need to be implemented in WooClient)
        # For now, we'll provide a template structure
        
        result = f"Sales Analytics (Last {days} days)\n"
        result += f"{'=' * 40}\n\n"
        
        result += "📊 Key Metrics:\n"
        result += "  • Total Revenue: $X,XXX (placeholder)\n"
        result += "  • Total Orders: XXX (placeholder)\n"
        result += "  • Average Order Value: $XXX (placeholder)\n"
        result += "  • Conversion Rate: X.X% (placeholder)\n\n"
        
        result += "🏆 Top Selling Products:\n"
        result += "  • Product A: XX units sold\n"
        result += "  • Product B: XX units sold\n"
        result += "  • Product C: XX units sold\n\n"
        
        result += "📈 Trends:\n"
        result += "  • Revenue Growth: +X% vs previous period\n"
        result += "  • Order Growth: +X% vs previous period\n\n"
        
        result += "💡 Recommendations:\n"
        result += "  • Focus on top-performing products\n"
        result += "  • Optimize underperforming categories\n"
        result += "  • Consider promotional campaigns\n"
        
        return result
        
    except Exception as e:
        return f"Error getting sales analytics: {str(e)}"


def inventory_alerts(threshold: int = 10) -> str:
    """Check inventory levels and provide low stock alerts."""
    try:
        client = get_woo_client()
        products = client.get_products(per_page=100)
        
        low_stock = []
        out_of_stock = []
        
        for product in products:
            stock_quantity = product.get('stock_quantity')
            stock_status = product.get('stock_status')
            
            if stock_status == 'outofstock':
                out_of_stock.append({
                    'id': product['id'],
                    'name': product['name'],
                    'stock_status': stock_status
                })
            elif stock_quantity and int(stock_quantity) <= threshold:
                low_stock.append({
                    'id': product['id'],
                    'name': product['name'],
                    'stock_quantity': stock_quantity,
                    'stock_status': stock_status
                })
        
        result = f"Inventory Alerts (Threshold: {threshold})\n"
        result += f"{'=' * 40}\n\n"
        
        result += f"🚨 Out of Stock: {len(out_of_stock)}\n"
        if out_of_stock:
            for product in out_of_stock[:10]:
                result += f"  • ID {product['id']}: {product['name']}\n"
            if len(out_of_stock) > 10:
                result += f"  ... and {len(out_of_stock) - 10} more\n"
        
        result += f"\n⚠️ Low Stock (≤{threshold}): {len(low_stock)}\n"
        if low_stock:
            for product in low_stock[:10]:
                result += f"  • ID {product['id']}: {product['name']} ({product['stock_quantity']} left)\n"
            if len(low_stock) > 10:
                result += f"  ... and {len(low_stock) - 10} more\n"
        
        if not low_stock and not out_of_stock:
            result += "✅ All products have adequate stock levels!\n"
        
        return result
        
    except Exception as e:
        return f"Error checking inventory alerts: {str(e)}"


def performance_dashboard() -> str:
    """Generate a comprehensive performance dashboard."""
    try:
        client = get_woo_client()
        
        # Get basic store stats
        products = client.get_products(per_page=100)
        categories = client.get_categories(per_page=100)
        
        total_products = len(products)
        published_products = sum(1 for p in products if p['status'] == 'publish')
        draft_products = sum(1 for p in products if p['status'] == 'draft')
        
        # Analyze content quality
        missing_content = sum(1 for p in products if not p.get('description', '').strip())
        missing_seo = sum(1 for p in products if not any(
            item['key'] == '_yoast_wpseo_title' and item.get('value')
            for item in p.get('meta_data', [])
        ))
        
        result = "Store Performance Dashboard\n"
        result += f"{'=' * 40}\n\n"
        
        result += "📊 Store Overview:\n"
        result += f"  • Total Products: {total_products}\n"
        result += f"  • Published: {published_products}\n"
        result += f"  • Drafts: {draft_products}\n"
        result += f"  • Categories: {len(categories)}\n\n"
        
        result += "🔧 Content Quality:\n"
        result += f"  • Products Missing Descriptions: {missing_content}\n"
        result += f"  • Products Missing SEO: {missing_seo}\n"
        result += f"  • Content Score: {((total_products - missing_content) / total_products * 100):.1f}%\n\n"
        
        result += "🎯 Optimization Opportunities:\n"
        if missing_content > 0:
            result += f"  • {missing_content} products need descriptions\n"
        if missing_seo > 0:
            result += f"  • {missing_seo} products need SEO optimization\n"
        if draft_products > 0:
            result += f"  • {draft_products} draft products to publish\n"
        
        if missing_content == 0 and missing_seo == 0:
            result += "  • All products are well-optimized! 🎉\n"
        
        return result
        
    except Exception as e:
        return f"Error generating performance dashboard: {str(e)}"




