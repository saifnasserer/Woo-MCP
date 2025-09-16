"""
Store Resources for WooCommerce MCP Server
"""
from typing import Optional, Dict, Any, List
from woo_client import WooClient

_woo_client: Optional[WooClient] = None

def get_woo_client():
    global _woo_client
    if _woo_client is None:
        _woo_client = WooClient()
    return _woo_client


def store_stats() -> str:
    """Get comprehensive store statistics and optimization insights."""
    try:
        client = get_woo_client()

        products = client.get_products(per_page=100)
        categories = client.get_categories(per_page=100)

        total_products = len(products)
        missing_description = 0
        missing_short_description = 0
        missing_seo = 0
        published_products = 0
        draft_products = 0

        for product in products:
            # Count by status
            if product['status'] == 'publish':
                published_products += 1
            elif product['status'] == 'draft':
                draft_products += 1

            # Check for missing content
            if not product.get('description', '').strip():
                missing_description += 1

            if not product.get('short_description', '').strip():
                missing_short_description += 1

            # Check SEO meta
            meta_data = product.get('meta_data', [])
            seo_title = next((item['value'] for item in meta_data if item['key'] == '_yoast_wpseo_title'), None)
            seo_desc = next((item['value'] for item in meta_data if item['key'] == '_yoast_wpseo_metadesc'), None)

            if not seo_title or not seo_desc:
                missing_seo += 1

        total_needing_optimization = len(set([
            i for i, product in enumerate(products)
            if (not product.get('description', '').strip() or
                not product.get('short_description', '').strip() or
                not any(item['key'] == '_yoast_wpseo_title' and item.get('value')
                        for item in product.get('meta_data', [])) or
                not any(item['key'] == '_yoast_wpseo_metadesc' and item.get('value')
                        for item in product.get('meta_data', [])))
        ]))

        content = f"""WooCommerce Store Statistics
        ===============================

        📊 Product Overview:
          Total Products: {total_products}
          Published: {published_products}
          Drafts: {draft_products}

        🔧 Optimization Opportunities:
          Products Needing Work: {total_needing_optimization}
          Missing Descriptions: {missing_description}
          Missing Short Descriptions: {missing_short_description}
          Missing SEO Data: {missing_seo}

        📁 Categories:
          Total Categories: {len(categories)}

        🎯 Priority Actions:
        """

        if total_needing_optimization > 0:
            content += f"  • {total_needing_optimization} products need content optimization\n"

        if missing_seo > 0:
            content += f"  • {missing_seo} products missing SEO metadata\n"

        if missing_description > 0:
            content += f"  • {missing_description} products need descriptions\n"

        if total_needing_optimization == 0:
            content += "  • All products are well-optimized! 🎉\n"

        optimization_percentage = (
                    (total_products - total_needing_optimization) / total_products * 100) if total_products > 0 else 100
        content += f"\n📈 Store Optimization Score: {optimization_percentage:.1f}%"

        return content

    except Exception as e:
        return f"Error fetching store statistics: {str(e)}"


def product_catalog() -> str:
    """Get a comprehensive product catalog overview."""
    try:
        client = get_woo_client()
        
        products = client.get_products(per_page=100)
        categories = client.get_categories(per_page=100)
        
        if not products:
            return "No products found in the store."
        
        # Organize by categories
        category_products = {}
        uncategorized_count = 0
        
        for product in products:
            product_categories = product.get('categories', [])
            if product_categories:
                for cat in product_categories:
                    cat_name = cat['name']
                    if cat_name not in category_products:
                        category_products[cat_name] = []
                    category_products[cat_name].append(product)
            else:
                uncategorized_count += 1
        
        result = "Product Catalog Overview\n"
        result += "=" * 40 + "\n\n"
        
        result += f"📊 Total Products: {len(products)}\n"
        result += f"📁 Categories: {len(categories)}\n"
        result += f"📦 Uncategorized: {uncategorized_count}\n\n"
        
        result += "📋 Products by Category:\n\n"
        
        for cat_name, cat_products in category_products.items():
            result += f"🏷️ {cat_name} ({len(cat_products)} products):\n"
            for product in cat_products[:5]:  # Show first 5 products
                result += f"  • {product['name']} (ID: {product['id']}) - ${product.get('price', 'N/A')}\n"
            if len(cat_products) > 5:
                result += f"  ... and {len(cat_products) - 5} more products\n"
            result += "\n"
        
        if uncategorized_count > 0:
            result += f"📦 Uncategorized Products ({uncategorized_count}):\n"
            uncategorized = [p for p in products if not p.get('categories')]
            for product in uncategorized[:5]:
                result += f"  • {product['name']} (ID: {product['id']}) - ${product.get('price', 'N/A')}\n"
            if len(uncategorized) > 5:
                result += f"  ... and {len(uncategorized) - 5} more products\n"
        
        return result
        
    except Exception as e:
        return f"Error fetching product catalog: {str(e)}"


def content_audit() -> str:
    """Perform a comprehensive content audit of the store."""
    try:
        client = get_woo_client()
        
        products = client.get_products(per_page=100)
        
        if not products:
            return "No products found to audit."
        
        # Audit categories
        issues = []
        recommendations = []
        
        # Check for missing descriptions
        missing_desc = []
        short_desc = []
        
        # Check for missing SEO
        missing_seo_title = []
        missing_seo_desc = []
        
        # Check for missing images
        missing_images = []
        
        # Check pricing
        missing_price = []
        zero_price = []
        
        for product in products:
            product_info = {
                'id': product['id'],
                'name': product['name'],
                'status': product['status']
            }
            
            # Check descriptions
            if not product.get('description', '').strip():
                missing_desc.append(product_info)
            elif len(product.get('description', '')) < 100:
                short_desc.append(product_info)
            
            if not product.get('short_description', '').strip():
                missing_desc.append(product_info)
            
            # Check SEO
            meta_data = product.get('meta_data', [])
            seo_title = next((item['value'] for item in meta_data if item['key'] == '_yoast_wpseo_title'), None)
            seo_desc = next((item['value'] for item in meta_data if item['key'] == '_yoast_wpseo_metadesc'), None)
            
            if not seo_title:
                missing_seo_title.append(product_info)
            if not seo_desc:
                missing_seo_desc.append(product_info)
            
            # Check images
            if not product.get('images'):
                missing_images.append(product_info)
            
            # Check pricing
            price = product.get('regular_price', '')
            if not price:
                missing_price.append(product_info)
            elif price == '0' or price == '0.00':
                zero_price.append(product_info)
        
        result = "Content Audit Report\n"
        result += "=" * 30 + "\n\n"
        
        result += f"📊 Products Audited: {len(products)}\n\n"
        
        # Missing descriptions
        result += f"📝 Missing Descriptions: {len(missing_desc)}\n"
        if missing_desc:
            for product in missing_desc[:5]:
                result += f"  • ID {product['id']}: {product['name']}\n"
            if len(missing_desc) > 5:
                result += f"  ... and {len(missing_desc) - 5} more\n"
        result += "\n"
        
        # Short descriptions
        result += f"📄 Short Descriptions (<100 chars): {len(short_desc)}\n"
        if short_desc:
            for product in short_desc[:5]:
                result += f"  • ID {product['id']}: {product['name']}\n"
            if len(short_desc) > 5:
                result += f"  ... and {len(short_desc) - 5} more\n"
        result += "\n"
        
        # SEO issues
        result += f"🔍 Missing SEO Titles: {len(missing_seo_title)}\n"
        result += f"🔍 Missing SEO Descriptions: {len(missing_seo_desc)}\n\n"
        
        # Image issues
        result += f"🖼️ Missing Images: {len(missing_images)}\n"
        if missing_images:
            for product in missing_images[:5]:
                result += f"  • ID {product['id']}: {product['name']}\n"
            if len(missing_images) > 5:
                result += f"  ... and {len(missing_images) - 5} more\n"
        result += "\n"
        
        # Pricing issues
        result += f"💰 Missing Prices: {len(missing_price)}\n"
        result += f"💰 Zero Prices: {len(zero_price)}\n\n"
        
        # Recommendations
        result += "💡 Recommendations:\n"
        if missing_desc:
            result += f"  • Write descriptions for {len(missing_desc)} products\n"
        if missing_seo_title or missing_seo_desc:
            result += f"  • Add SEO metadata for {len(set([p['id'] for p in missing_seo_title + missing_seo_desc]))} products\n"
        if missing_images:
            result += f"  • Add images for {len(missing_images)} products\n"
        if missing_price or zero_price:
            result += f"  • Fix pricing for {len(missing_price + zero_price)} products\n"
        
        return result
        
    except Exception as e:
        return f"Error performing content audit: {str(e)}"


def performance_metrics() -> str:
    """Get store performance metrics and KPIs."""
    try:
        client = get_woo_client()
        
        products = client.get_products(per_page=100)
        categories = client.get_categories(per_page=100)
        
        if not products:
            return "No products found for performance analysis."
        
        # Calculate metrics
        total_products = len(products)
        published = sum(1 for p in products if p['status'] == 'publish')
        drafts = sum(1 for p in products if p['status'] == 'draft')
        
        # Content quality metrics
        with_descriptions = sum(1 for p in products if p.get('description', '').strip())
        with_short_descriptions = sum(1 for p in products if p.get('short_description', '').strip())
        with_images = sum(1 for p in products if p.get('images'))
        
        # SEO metrics
        with_seo = sum(1 for p in products if any(
            item['key'] in ['_yoast_wpseo_title', '_yoast_wpseo_metadesc'] and item.get('value')
            for item in p.get('meta_data', [])
        ))
        
        # Pricing metrics
        with_prices = sum(1 for p in products if p.get('regular_price') and p.get('regular_price') != '0')
        
        # Calculate percentages
        content_score = ((with_descriptions + with_short_descriptions) / (total_products * 2)) * 100
        seo_score = (with_seo / total_products) * 100
        image_score = (with_images / total_products) * 100
        pricing_score = (with_prices / total_products) * 100
        
        # Overall score
        overall_score = (content_score + seo_score + image_score + pricing_score) / 4
        
        result = "Store Performance Metrics\n"
        result += "=" * 35 + "\n\n"
        
        result += "📊 Basic Metrics:\n"
        result += f"  • Total Products: {total_products}\n"
        result += f"  • Published: {published} ({published/total_products*100:.1f}%)\n"
        result += f"  • Drafts: {drafts} ({drafts/total_products*100:.1f}%)\n"
        result += f"  • Categories: {len(categories)}\n\n"
        
        result += "📈 Quality Scores:\n"
        result += f"  • Content Score: {content_score:.1f}%\n"
        result += f"    - With Descriptions: {with_descriptions}/{total_products}\n"
        result += f"    - With Short Descriptions: {with_short_descriptions}/{total_products}\n"
        result += f"  • SEO Score: {seo_score:.1f}%\n"
        result += f"    - With SEO Metadata: {with_seo}/{total_products}\n"
        result += f"  • Image Score: {image_score:.1f}%\n"
        result += f"    - With Images: {with_images}/{total_products}\n"
        result += f"  • Pricing Score: {pricing_score:.1f}%\n"
        result += f"    - With Prices: {with_prices}/{total_products}\n\n"
        
        result += f"🎯 Overall Store Score: {overall_score:.1f}%\n\n"
        
        # Performance rating
        if overall_score >= 90:
            rating = "Excellent 🎉"
            color = "🟢"
        elif overall_score >= 75:
            rating = "Good 👍"
            color = "🟡"
        elif overall_score >= 60:
            rating = "Fair ⚠️"
            color = "🟠"
        else:
            rating = "Needs Improvement 🔴"
            color = "🔴"
        
        result += f"Performance Rating: {color} {rating}\n\n"
        
        # Recommendations
        result += "💡 Top Improvement Areas:\n"
        if content_score < 80:
            result += f"  • Improve content quality ({content_score:.1f}% → target 90%+)\n"
        if seo_score < 70:
            result += f"  • Add SEO metadata ({seo_score:.1f}% → target 80%+)\n"
        if image_score < 85:
            result += f"  • Add product images ({image_score:.1f}% → target 90%+)\n"
        if pricing_score < 95:
            result += f"  • Fix pricing issues ({pricing_score:.1f}% → target 95%+)\n"
        
        return result
        
    except Exception as e:
        return f"Error calculating performance metrics: {str(e)}"




