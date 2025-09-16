"""
Content Generation Prompts for WooCommerce MCP Server
"""
from typing import Optional, Dict, Any, List
from woo_client import WooClient

_woo_client: Optional[WooClient] = None

def get_woo_client():
    global _woo_client
    if _woo_client is None:
        _woo_client = WooClient()
    return _woo_client


def generate_product_description_prompt(
    product_name: str,
    product_type: str = "laptop",
    specifications: Optional[Dict[str, str]] = None,
    target_audience: str = "professionals"
) -> str:
    """Generate a prompt for creating detailed product descriptions."""
    
    # Default specifications if none provided
    if not specifications:
        specifications = {
            "processor": "Intel Core i7",
            "graphics": "NVIDIA Quadro",
            "ram": "16GB DDR4",
            "storage": "512GB SSD",
            "display": "15.6 inch FHD",
            "battery": "90Wh",
            "weight": "2.6kg"
        }
    
    prompt = f"""You are an expert e-commerce content writer specializing in {product_type} products for {target_audience}.

Create a detailed, engaging product description for: {product_name}

PRODUCT SPECIFICATIONS:
"""
    
    for spec, value in specifications.items():
        prompt += f"• {spec.title()}: {value}\n"
    
    prompt += f"""
REQUIREMENTS:
1. Write in Arabic (Egyptian dialect where appropriate)
2. Use the exact HTML structure provided below
3. Make it professional yet engaging
4. Highlight key benefits and features
5. Use persuasive language that converts visitors to customers
6. Include technical details in an accessible way

HTML STRUCTURE TO FOLLOW:
```html
<!-- المعالج -->
<div style="background-color: #e6f0fa; padding: 25px; margin-bottom: 20px; border-radius: 12px; border: 1px solid #cbddee;">
<h3 style="font-size: 20px; font-weight: bold; margin-bottom: 10px; color: #004080;">المعالج</h3>
<p style="font-size: 18px;">[Your content here]</p>
</div>

<!-- كارت الشاشة -->
<div style="background-color: #e6f0fa; padding: 25px; margin-bottom: 20px; border-radius: 12px; border: 1px solid #cbddee;">
<h3 style="font-size: 20px; font-weight: bold; margin-bottom: 10px; color: #004080;">كارت الشاشة</h3>
<p style="font-size: 18px;">[Your content here]</p>
</div>

<!-- الرام -->
<div style="background-color: #fefefe; padding: 25px; margin-bottom: 20px; border-radius: 12px; border: 1px solid #ddd;">
<h3 style="font-size: 20px; font-weight: bold; margin-bottom: 10px; color: #333;">الرام</h3>
<p style="font-size: 18px;">[Your content here]</p>
</div>

<!-- التخزين -->
<div style="background-color: #fefefe; padding: 25px; margin-bottom: 20px; border-radius: 12px; border: 1px solid #ddd;">
<h3 style="font-size: 20px; font-weight: bold; margin-bottom: 10px; color: #333;">التخزين</h3>
<p style="font-size: 18px;">[Your content here]</p>
</div>

<!-- الشاشة -->
<div style="background-color: #e6f0fa; padding: 25px; margin-bottom: 20px; border-radius: 12px; border: 1px solid #cbddee;">
<h3 style="font-size: 20px; font-weight: bold; margin-bottom: 10px; color: #004080;">الشاشة</h3>
<p style="font-size: 18px;">[Your content here]</p>
</div>

<!-- البطارية -->
<div style="background-color: #e6f0fa; padding: 25px; margin-bottom: 20px; border-radius: 12px; border: 1px solid #cbddee;">
<h3 style="font-size: 20px; font-weight: bold; margin-bottom: 10px; color: #004080;">البطارية</h3>
<p style="font-size: 18px;">[Your content here]</p>
</div>

<!-- الوزن والأبعاد -->
<div style="background-color: #fefefe; padding: 25px; margin-bottom: 20px; border-radius: 12px; border: 1px solid #ddd;">
<h3 style="font-size: 20px; font-weight: bold; margin-bottom: 10px; color: #333;">الوزن والأبعاد</h3>
<p style="font-size: 18px;">[Your content here]</p>
</div>

<!-- المداخل والمخارج -->
<div style="background-color: #f6fff5; padding: 25px; margin-bottom: 20px; border-radius: 12px; border: 1px solid #cde8cd;">
<h3 style="font-size: 20px; font-weight: bold; margin-bottom: 10px; color: #2e7d32;">المداخل والمخارج</h3>
<ul style="font-size: 18px; padding-left: 20px; margin: 0;">
 	<li>[Port 1]</li>
 	<li>[Port 2]</li>
 	<li>[Port 3]</li>
 	<li>[etc.]</li>
</ul>
</div>

<!-- نظام التشغيل -->
<div style="background-color: #fefefe; padding: 25px; margin-bottom: 20px; border-radius: 12px; border: 1px solid #ddd;">
<h3 style="font-size: 20px; font-weight: bold; margin-bottom: 10px; color: #333;">نظام التشغيل</h3>
<p style="font-size: 18px;">[Your content here]</p>
</div>
```

TONE AND STYLE:
- Professional but accessible
- Technical accuracy with clear explanations
- Benefits-focused (what it does for the user)
- Egyptian Arabic with some technical English terms where appropriate
- Convincing and persuasive

Please generate the complete HTML description following this structure and requirements."""
    
    return prompt


def generate_short_description_prompt(
    product_name: str,
    key_specs: Optional[List[str]] = None
) -> str:
    """Generate a prompt for creating short product descriptions."""
    
    if not key_specs:
        key_specs = [
            "Intel Core i7-10750H (تردد يصل إلى 5.0GHz)",
            "NVIDIA Quadro T1000 (4 جيجابايت GDDR6)",
            "16 GB DDR4 (قابلة للترقية حتى 64 جيجابايت)",
            "512 GB SSD NVMe (قابل للترقية حتى 2TB مع دعم HDD إضافي)",
            "15.6 بوصة FHD (1920 × 1080) IPS مضادة للانعكاس"
        ]
    
    prompt = f"""You are an expert e-commerce copywriter. Create a compelling short description for: {product_name}

KEY SPECIFICATIONS TO HIGHLIGHT:
"""
    
    for spec in key_specs:
        prompt += f"• {spec}\n"
    
    prompt += f"""
REQUIREMENTS:
1. Write in Arabic (Egyptian dialect)
2. Use the exact HTML table structure provided
3. Keep it concise but informative
4. Highlight the most important selling points
5. Include a compelling summary paragraph
6. Focus on benefits, not just features

HTML STRUCTURE TO FOLLOW:
```html
<div style="padding: 25px; margin-bottom: 25px; border-radius: 10px;">
<table style="width: 100%; font-size: 18px; margin-top: 10px; border-collapse: collapse; text-align: left; color: #000;">
<tbody>
<tr>
<td style="padding: 12px; border: 1px solid #dddddd; text-align: left; color: #000;">[Specification 1]</td>
<td style="padding: 12px; border: 1px solid #dddddd; text-align: left; color: #000;"><strong>[Category 1]</strong></td>
</tr>
<tr>
<td style="padding: 12px; border: 1px solid #dddddd; text-align: left; color: #000;">[Specification 2]</td>
<td style="padding: 12px; border: 1px solid #dddddd; text-align: left; color: #000;"><strong>[Category 2]</strong></td>
</tr>
<tr>
<td style="padding: 12px; border: 1px solid #dddddd; text-align: left; color: #000;">[Specification 3]</td>
<td style="padding: 12px; border: 1px solid #dddddd; text-align: left; color: #000;"><strong>[Category 3]</strong></td>
</tr>
<tr>
<td style="padding: 12px; border: 1px solid #dddddd; text-align: left; color: #000;">[Specification 4]</td>
<td style="padding: 12px; border: 1px solid #dddddd; text-align: left; color: #000;"><strong>[Category 4]</strong></td>
</tr>
<tr>
<td style="padding: 12px; border: 1px solid #dddddd; text-align: left; color: #000;">[Specification 5]</td>
<td style="padding: 12px; border: 1px solid #dddddd; text-align: left; color: #000;"><strong>[Category 5]</strong></td>
</tr>
</tbody>
</table>
<p style="color: #000; margin-top: 15px;">[Compelling summary paragraph that explains the product's value proposition and target audience]</p>
</div>
```

TONE AND STYLE:
- Concise and punchy
- Benefits-focused
- Professional yet accessible
- Egyptian Arabic with technical accuracy
- Action-oriented language

Please generate the complete HTML short description following this structure."""
    
    return prompt


def generate_seo_metadata_prompt(
    product_name: str,
    product_type: str,
    key_features: List[str],
    target_keywords: List[str]
) -> str:
    """Generate a prompt for creating SEO metadata."""
    
    prompt = f"""You are an SEO expert specializing in e-commerce optimization. Create SEO metadata for: {product_name}

PRODUCT INFORMATION:
• Product Type: {product_type}
• Key Features: {', '.join(key_features)}
• Target Keywords: {', '.join(target_keywords)}

REQUIREMENTS:
1. Create a compelling SEO title (max 60 characters)
2. Write an engaging meta description (max 160 characters)
3. Suggest focus keywords for optimization
4. Ensure natural keyword integration
5. Write in Arabic for Egyptian market
6. Include call-to-action elements

SEO TITLE GUIDELINES:
- Include main keyword
- Be compelling and click-worthy
- Mention key benefit or feature
- Stay under 60 characters
- Use title case

META DESCRIPTION GUIDELINES:
- Include target keywords naturally
- Highlight key benefits
- Include call-to-action
- Stay under 160 characters
- Be engaging and informative

OUTPUT FORMAT:
SEO Title: [Your optimized title here]
Meta Description: [Your optimized description here]
Focus Keywords: [Primary keyword], [Secondary keyword], [Long-tail keyword]
Additional Keywords: [Supporting keywords]

Please generate the SEO metadata following these guidelines."""
    
    return prompt


def analyze_store_prompt(include_products: bool = True, max_products: int = 50) -> str:
    """Generate a comprehensive store analysis prompt for AI consultation."""
    try:
        prompt = "You are a WooCommerce store optimization consultant specialized in SEO and product optimization. "

        client = get_woo_client()
        max_products = min(max_products, 100)
        products = client.get_products(per_page=max_products)
        categories = client.get_categories(per_page=100)

        analysis = {
            'total_products': len(products),
            'published': sum(1 for p in products if p['status'] == 'publish'),
            'drafts': sum(1 for p in products if p['status'] == 'draft'),
            'missing_description': [],
            'missing_short_description': [],
            'missing_seo': [],
            'low_quality_content': [],
            'categories_analysis': {}
        }

        for product in products:
            product_info = {
                'id': product['id'],
                'name': product['name'],
                'status': product['status'],
                'price': product.get('price', '0')
            }

            # Check descriptions
            description = product.get('description', '').strip()
            short_description = product.get('short_description', '').strip()

            if not description:
                analysis['missing_description'].append(product_info)
            elif len(description) < 100:
                analysis['low_quality_content'].append({**product_info, 'issue': 'Short description (<100 chars)'})

            if not short_description:
                analysis['missing_short_description'].append(product_info)

            # Check SEO
            meta_data = product.get('meta_data', [])
            seo_title = next((item['value'] for item in meta_data if item['key'] == '_yoast_wpseo_title'), None)
            seo_desc = next((item['value'] for item in meta_data if item['key'] == '_yoast_wpseo_metadesc'), None)

            if not seo_title or not seo_desc:
                analysis['missing_seo'].append(product_info)

        # Analyze categories
        for category in categories:
            analysis['categories_analysis'][category['name']] = {
                'id': category['id'],
                'product_count': category['count'],
                'has_description': bool(category.get('description', '').strip())
            }

        prompt += f"""
STORE OVERVIEW:
- Total Products Analyzed: {analysis['total_products']}
- Published Products: {analysis['published']}
- Draft Products: {analysis['drafts']}
- Total Categories: {len(categories)}

CONTENT ISSUES FOUND:
- Products Missing Descriptions: {len(analysis['missing_description'])}
- Products Missing Short Descriptions: {len(analysis['missing_short_description'])}
- Products Missing SEO Data: {len(analysis['missing_seo'])}
- Products with Low-Quality Content: {len(analysis['low_quality_content'])}

"""

        if include_products and analysis['missing_description']:
            prompt += f"\nPRODUCTS MISSING DESCRIPTIONS ({len(analysis['missing_description'])}):\n"
            for product in analysis['missing_description'][:10]:
                prompt += f"- ID {product['id']}: {product['name']} (${product['price']})\n"
            if len(analysis['missing_description']) > 10:
                prompt += f"... and {len(analysis['missing_description']) - 10} more\n"

        if include_products and analysis['missing_seo']:
            prompt += f"\nPRODUCTS MISSING SEO DATA ({len(analysis['missing_seo'])}):\n"
            for product in analysis['missing_seo'][:10]:
                prompt += f"- ID {product['id']}: {product['name']} (${product['price']})\n"
            if len(analysis['missing_seo']) > 10:
                prompt += f"... and {len(analysis['missing_seo']) - 10} more\n"

            prompt += f"""
CATEGORY ANALYSIS:
"""
        for cat_name, cat_data in list(analysis['categories_analysis'].items())[:10]:
            prompt += f"- {cat_name}: {cat_data['product_count']} products, {'✓' if cat_data['has_description'] else '✗'} description\n"

        prompt += """

Please provide:

1. PRIORITY ASSESSMENT (High/Medium/Low for each issue)
2. ACTIONABLE RECOMMENDATIONS with specific steps
3. CONTENT STRATEGY suggestions for improving product descriptions
4. SEO OPTIMIZATION roadmap
5. ESTIMATED TIMELINE for implementing improvements
6. POTENTIAL IMPACT on store performance

Focus on:
- Quick wins that can be implemented immediately
- Long-term strategies for content improvement
- SEO best practices for e-commerce
- User experience improvements
- Conversion optimization opportunities

Provide specific, actionable advice that a store owner can implement right away.
"""

        return prompt

    except Exception as e:
        return f"Error generating store analysis prompt: {str(e)}"


def bulk_generate_seo_prompt(category_id: Optional[int] = None, limit: int = 20) -> str:
    """Generate SEO metadata for products missing SEO data."""
    try:
        client = get_woo_client()

        # Get parameters
        params = {'per_page': min(limit, 50)}

        if category_id:
            params['category'] = str(category_id)

        # Fetch products
        products = client.get_products(**params)

        # Filter products missing SEO data
        products_needing_seo = []

        for product in products:
            meta_data = product.get('meta_data', [])
            seo_title = next((item['value'] for item in meta_data if item['key'] == '_yoast_wpseo_title'), None)
            seo_desc = next((item['value'] for item in meta_data if item['key'] == '_yoast_wpseo_metadesc'), None)

            if not seo_title or not seo_desc:
                products_needing_seo.append({
                    'id': product['id'],
                    'name': product['name'],
                    'description': product.get('description', ''),
                    'short_description': product.get('short_description', ''),
                    'price': product.get('price', ''),
                    'categories': [cat['name'] for cat in product.get('categories', [])],
                    'missing_seo_title': not seo_title,
                    'missing_seo_desc': not seo_desc
                })

        if not products_needing_seo:
            return "Great news! All products in the specified range already have SEO metadata configured."

        prompt_text = f"""You are an SEO expert helping to optimize WooCommerce products. Please generate SEO metadata for the following {len(products_needing_seo)} products that are missing SEO data.

For each product, provide:
1. SEO Title (max 60 characters) - should be compelling and include key product terms
2. Meta Description (max 160 characters) - should be engaging and encourage clicks
3. Use natural language keywords

Products needing SEO optimization:

"""

        for i, product in enumerate(products_needing_seo, 1):
            prompt_text += f"""
Product {i}:
- ID: {product['id']}
- Name: {product['name']}
- Price: ${product['price']}
- Categories: {', '.join(product['categories']) if product['categories'] else 'Uncategorized'}
- Description: {product['description'][:200]}{'...' if len(product['description']) > 200 else ''}
- Missing: {'SEO Title' if product['missing_seo_title'] else ''}{', ' if product['missing_seo_title'] and product['missing_seo_desc'] else ''}{'Meta Description' if product['missing_seo_desc'] else ''}

"""

        prompt_text += """
Please provide the SEO metadata in this format for each product:

Product ID [ID]:
SEO Title: [Your optimized title here]
Meta Description: [Your optimized description here]

Focus on:
- Including relevant keywords naturally
- Making titles and descriptions compelling for users
- Staying within character limits
- Highlighting unique selling points
- Using action-oriented language where appropriate
"""

        return prompt_text

    except Exception as e:
        return f"Error generating SEO prompt: {str(e)}"




