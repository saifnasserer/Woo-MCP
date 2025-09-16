"""
SEO Optimization Tools for RankMath Integration
"""

from typing import Dict, Any, List, Optional
import re
import sys
import os

# Add the src directory to the path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from woo_client import WooClient

# Global client instance
_woo_client = None

def get_woo_client():
    """Get or create WooClient instance."""
    global _woo_client
    if _woo_client is None:
        _woo_client = WooClient()
    return _woo_client


def optimize_content_for_focus_keyword(content: str, focus_keyword: str, title: str = "", meta_description: str = "", url_slug: str = "") -> Dict[str, Any]:
    """
    Analyze and optimize content for focus keyword based on RankMath 100/100 scoring system.
    
    Based on RankMath's official documentation: https://rankmath.com/kb/score-100-in-tests/
    
    Args:
        content: The content to analyze
        focus_keyword: The focus keyword to optimize for
        title: The page title (optional)
        meta_description: The meta description (optional)
        url_slug: The URL slug (optional)
    
    Returns:
        Dictionary with comprehensive RankMath-style analysis
    """
    if not content or not focus_keyword:
        return {"error": "Content and focus keyword are required"}
    
    content_lower = content.lower()
    keyword_lower = focus_keyword.lower()
    
    # Remove HTML tags for analysis
    content_text = re.sub(r'<[^>]+>', ' ', content)
    content_text = re.sub(r'\s+', ' ', content_text).strip()
    
    # Count keyword occurrences
    keyword_count = content_lower.count(keyword_lower)
    word_count = len(content_text.split())
    keyword_density = (keyword_count / word_count * 100) if word_count > 0 else 0
    
    # Comprehensive analysis following RankMath's scoring system
    analysis = {
        "focus_keyword": focus_keyword,
        "content_length": len(content_text),
        "word_count": word_count,
        "keyword_count": keyword_count,
        "keyword_density": round(keyword_density, 2),
        "overall_score": 0,
        "basic_seo_score": 0,
        "additional_seo_score": 0,
        "title_readability_score": 0,
        "content_readability_score": 0,
        "suggestions": [],
        "basic_seo": {},
        "additional_seo": {},
        "title_readability": {},
        "content_readability": {}
    }
    
    # ============================================================================
    # BASIC SEO TESTS (Following RankMath's Basic SEO section)
    # ============================================================================
    basic_seo = {}
    
    # 1. Focus Keyword in Title
    title_lower = title.lower() if title else ""
    basic_seo["focus_keyword_in_title"] = keyword_lower in title_lower
    if not basic_seo["focus_keyword_in_title"] and title:
        analysis["suggestions"].append("Add focus keyword to the title")
    
    # 2. Focus Keyword in Meta Description
    meta_desc_lower = meta_description.lower() if meta_description else ""
    basic_seo["focus_keyword_in_meta_description"] = keyword_lower in meta_desc_lower
    if not basic_seo["focus_keyword_in_meta_description"] and meta_description:
        analysis["suggestions"].append("Add focus keyword to the meta description")
    
    # 3. Focus Keyword in URL
    url_slug_lower = url_slug.lower() if url_slug else ""
    basic_seo["focus_keyword_in_url"] = keyword_lower.replace(' ', '-') in url_slug_lower or keyword_lower.replace(' ', '_') in url_slug_lower
    if not basic_seo["focus_keyword_in_url"] and url_slug:
        analysis["suggestions"].append("Add focus keyword to the URL slug")
    
    # 4. Focus Keyword at Beginning of Content
    first_100_words = ' '.join(content_text.split()[:100]).lower()
    basic_seo["focus_keyword_at_beginning"] = keyword_lower in first_100_words
    if not basic_seo["focus_keyword_at_beginning"]:
        analysis["suggestions"].append("Add focus keyword within the first 100 words of content")
    
    # 5. Focus Keyword in Content
    basic_seo["focus_keyword_in_content"] = keyword_count > 0
    if not basic_seo["focus_keyword_in_content"]:
        analysis["suggestions"].append("Add focus keyword to the content")
    
    # Calculate Basic SEO score
    basic_seo_passed = sum(1 for check in basic_seo.values() if check)
    analysis["basic_seo_score"] = round((basic_seo_passed / len(basic_seo)) * 100) if basic_seo else 0
    analysis["basic_seo"] = basic_seo
    
    # ============================================================================
    # ADDITIONAL SEO TESTS (Following RankMath's Additional SEO section)
    # ============================================================================
    additional_seo = {}
    
    # 1. Keyword Density (0.5-2.5% optimal according to RankMath)
    if 0.5 <= keyword_density <= 2.5:
        additional_seo["keyword_density_optimal"] = True
    elif keyword_density < 0.5:
        additional_seo["keyword_density_low"] = True
        analysis["suggestions"].append("Increase keyword density (currently {:.1f}%, aim for 0.5-2.5%)".format(keyword_density))
    else:
        additional_seo["keyword_density_high"] = True
        analysis["suggestions"].append("Reduce keyword density (currently {:.1f}%, aim for 0.5-2.5%)".format(keyword_density))
    
    # 2. Content Length (600+ words for best results)
    if word_count >= 600:
        additional_seo["content_length_optimal"] = True
    elif word_count >= 300:
        additional_seo["content_length_good"] = True
    else:
        additional_seo["content_length_short"] = True
        analysis["suggestions"].append("Increase content length (currently {} words, aim for 600+ for best results)".format(word_count))
    
    # 3. External Links (at least 1 external link recommended)
    external_links = len(re.findall(r'href=["\']https?://(?!yourdomain)', content))
    additional_seo["has_external_links"] = external_links > 0
    if not additional_seo["has_external_links"]:
        analysis["suggestions"].append("Add at least one external link to authoritative sources")
    
    # 4. Internal Links (at least 1 internal link recommended)
    internal_links = len(re.findall(r'href=["\'](?!https?://)', content))
    additional_seo["has_internal_links"] = internal_links > 0
    if not additional_seo["has_internal_links"]:
        analysis["suggestions"].append("Add internal links to related content")
    
    # Calculate Additional SEO score
    additional_seo_passed = sum(1 for check in additional_seo.values() if check)
    analysis["additional_seo_score"] = round((additional_seo_passed / len(additional_seo)) * 100) if additional_seo else 0
    analysis["additional_seo"] = additional_seo
    
    # ============================================================================
    # TITLE READABILITY TESTS
    # ============================================================================
    title_readability = {}
    
    if title:
        # 1. Title Length (30-60 characters optimal)
        title_length = len(title)
        if 30 <= title_length <= 60:
            title_readability["title_length_optimal"] = True
        else:
            title_readability["title_length_suboptimal"] = True
            if title_length < 30:
                analysis["suggestions"].append("Increase title length (currently {} chars, aim for 30-60)".format(title_length))
            else:
                analysis["suggestions"].append("Reduce title length (currently {} chars, aim for 30-60)".format(title_length))
        
        # 2. Title starts with focus keyword
        title_readability["title_starts_with_keyword"] = title_lower.startswith(keyword_lower)
        if not title_readability["title_starts_with_keyword"]:
            analysis["suggestions"].append("Start the title with your focus keyword")
        
        # 3. Title doesn't have excessive keywords
        title_keyword_count = title_lower.count(keyword_lower)
        title_readability["title_not_overoptimized"] = title_keyword_count <= 2
        if not title_readability["title_not_overoptimized"]:
            analysis["suggestions"].append("Reduce keyword repetition in title")
    
    analysis["title_readability_score"] = round((sum(1 for check in title_readability.values() if check) / len(title_readability)) * 100) if title_readability else 0
    analysis["title_readability"] = title_readability
    
    # ============================================================================
    # CONTENT READABILITY TESTS
    # ============================================================================
    content_readability = {}
    
    # 1. Has headings (H1, H2, H3, etc.)
    headings = re.findall(r'<h[1-6][^>]*>.*?</h[1-6]>', content, re.IGNORECASE)
    content_readability["has_headings"] = len(headings) > 0
    if not content_readability["has_headings"]:
        analysis["suggestions"].append("Add headings (H1, H2, H3) to structure your content")
    
    # 2. Has table of contents (TOC)
    toc_indicators = ['table of contents', 'contents', 'toc', 'index']
    content_readability["has_table_of_contents"] = any(indicator in content_lower for indicator in toc_indicators)
    if not content_readability["has_table_of_contents"]:
        analysis["suggestions"].append("Consider adding a table of contents for longer content")
    
    # 3. Short paragraphs (no paragraph over 120 words)
    paragraphs = re.split(r'</p>|<br\s*/?>|\n\s*\n', content)
    long_paragraphs = []
    for para in paragraphs:
        para_text = re.sub(r'<[^>]+>', ' ', para).strip()
        para_word_count = len(para_text.split())
        if para_word_count > 120:
            long_paragraphs.append(para_word_count)
    
    content_readability["short_paragraphs"] = len(long_paragraphs) == 0
    if not content_readability["short_paragraphs"]:
        analysis["suggestions"].append("Break down long paragraphs (found {} paragraphs over 120 words)".format(len(long_paragraphs)))
    
    # 4. Has media (images/videos) - at least 4 for 100% score
    media_count = len(re.findall(r'<img[^>]*>|<video[^>]*>', content, re.IGNORECASE))
    if media_count >= 4:
        content_readability["sufficient_media"] = True
        content_readability["media_score_100"] = True
    elif media_count > 0:
        content_readability["has_media"] = True
        analysis["suggestions"].append("Add more media (currently {} images/videos, aim for 4+ for 100% score)".format(media_count))
    else:
        content_readability["no_media"] = True
        analysis["suggestions"].append("Add images or videos to your content")
    
    # 5. Content has good structure
    content_readability["good_structure"] = (
        content_readability.get("has_headings", False) and 
        content_readability.get("short_paragraphs", False) and
        content_readability.get("has_media", False)
    )
    
    analysis["content_readability_score"] = round((sum(1 for check in content_readability.values() if check) / len(content_readability)) * 100) if content_readability else 0
    analysis["content_readability"] = content_readability
    
    # ============================================================================
    # CALCULATE OVERALL SCORE
    # ============================================================================
    scores = [
        analysis["basic_seo_score"],
        analysis["additional_seo_score"], 
        analysis["title_readability_score"],
        analysis["content_readability_score"]
    ]
    analysis["overall_score"] = round(sum(scores) / len(scores)) if scores else 0
    
    return analysis


def generate_seo_optimized_content(product_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Generate SEO-optimized content suggestions for a product.
    
    Args:
        product_data: Product information including name, description, focus_keyword
    
    Returns:
        Dictionary with optimized content suggestions
    """
    if not product_data.get("focus_keyword"):
        return {"error": "Focus keyword is required for SEO optimization"}
    
    focus_keyword = product_data["focus_keyword"]
    product_name = product_data.get("name", "")
    description = product_data.get("description", "")
    short_description = product_data.get("short_description", "")
    
    suggestions = {
        "focus_keyword": focus_keyword,
        "optimized_title": "",
        "optimized_meta_description": "",
        "content_analysis": {},
        "recommendations": []
    }
    
    # Generate optimized title
    if product_name and focus_keyword:
        if focus_keyword.lower() not in product_name.lower():
            suggestions["optimized_title"] = f"{product_name} - {focus_keyword.title()}"
        else:
            suggestions["optimized_title"] = product_name
    
    # Generate optimized meta description
    if focus_keyword:
        base_desc = f"Shop {focus_keyword} at the best prices. "
        if product_name:
            base_desc += f"{product_name} offers premium quality and performance. "
        base_desc += "Fast shipping, warranty included. Order now!"
        
        # Ensure it's under 160 characters
        if len(base_desc) > 160:
            base_desc = base_desc[:157] + "..."
        
        suggestions["optimized_meta_description"] = base_desc
    
    # Analyze content
    if description:
        suggestions["content_analysis"] = optimize_content_for_focus_keyword(description, focus_keyword)
    
    # Generate recommendations
    recommendations = []
    
    if not suggestions["optimized_title"]:
        recommendations.append("Add focus keyword to product title")
    
    if not suggestions["optimized_meta_description"]:
        recommendations.append("Create SEO-optimized meta description")
    
    if description and suggestions["content_analysis"].get("optimization_score", 0) < 75:
        recommendations.append("Improve content optimization for better SEO score")
    
    suggestions["recommendations"] = recommendations
    
    return suggestions


def update_product_seo_score(product_id: int) -> str:
    """
    Trigger RankMath to recalculate SEO score for a product.
    
    Args:
        product_id: The product ID to update
    
    Returns:
        Status message
    """
    try:
        client = get_woo_client()
        
        # Get current product data
        product = client.get_product_by_id(product_id)
        if not product:
            return f"Product {product_id} not found"
        
        # Update the product to trigger RankMath recalculation
        update_data = {
            "meta_data": [
                {
                    "key": "rank_math_internal_links_processed",
                    "value": "1"
                }
            ]
        }
        
        client.update_product(product_id, update_data)
        
        return f"✅ SEO score recalculation triggered for product {product_id}"
        
    except Exception as e:
        return f"Error updating SEO score: {str(e)}"


def analyze_product_rankmath_score(product_id: int) -> Dict[str, Any]:
    """
    Analyze a single product using RankMath's 100/100 scoring system.
    
    Args:
        product_id: The product ID to analyze
    
    Returns:
        Comprehensive RankMath analysis
    """
    try:
        client = get_woo_client()
        product = client.get_product_by_id(product_id)
        
        if not product:
            return {"error": f"Product {product_id} not found"}
        
        # Extract product data
        name = product.get("name", "")
        description = product.get("description", "")
        short_description = product.get("short_description", "")
        slug = product.get("slug", "")
        
        # Extract SEO meta data
        meta_data = product.get("meta_data", [])
        meta_dict = {meta["key"]: meta["value"] for meta in meta_data}
        
        focus_keyword = meta_dict.get("rank_math_focus_keyword", "")
        seo_title = meta_dict.get("rank_math_title", name)
        seo_description = meta_dict.get("rank_math_description", "")
        
        if not focus_keyword:
            return {"error": f"Product {product_id} has no focus keyword set"}
        
        # Perform comprehensive analysis
        analysis = optimize_content_for_focus_keyword(
            content=description,
            focus_keyword=focus_keyword,
            title=seo_title,
            meta_description=seo_description,
            url_slug=slug
        )
        
        # Add product-specific information
        analysis["product_id"] = product_id
        analysis["product_name"] = name
        analysis["product_slug"] = slug
        analysis["seo_title"] = seo_title
        analysis["seo_description"] = seo_description
        analysis["focus_keyword"] = focus_keyword
        
        # Calculate improvement potential
        max_possible_score = 100
        current_score = analysis.get("overall_score", 0)
        improvement_potential = max_possible_score - current_score
        
        analysis["improvement_potential"] = improvement_potential
        analysis["score_grade"] = (
            "Excellent" if current_score >= 90 else
            "Good" if current_score >= 70 else
            "Fair" if current_score >= 50 else
            "Poor"
        )
        
        return analysis
        
    except Exception as e:
        return {"error": f"Error analyzing product {product_id}: {str(e)}"}


def bulk_optimize_products_seo(product_ids: List[int]) -> str:
    """
    Bulk optimize SEO for multiple products using RankMath's 100/100 scoring system.
    
    Args:
        product_ids: List of product IDs to optimize
    
    Returns:
        Status message with optimization results
    """
    try:
        results = []
        total_score = 0
        analyzed_count = 0
        
        for product_id in product_ids:
            try:
                analysis = analyze_product_rankmath_score(product_id)
                
                if "error" in analysis:
                    results.append(f"❌ Product {product_id}: {analysis['error']}")
                    continue
                
                product_name = analysis.get("product_name", f"Product {product_id}")
                score = analysis.get("overall_score", 0)
                grade = analysis.get("score_grade", "Unknown")
                focus_keyword = analysis.get("focus_keyword", "")
                
                # Format result based on score
                if score >= 90:
                    emoji = "🏆"
                    status = "Excellent"
                elif score >= 70:
                    emoji = "🎯"
                    status = "Good"
                elif score >= 50:
                    emoji = "⚠️"
                    status = "Fair"
                else:
                    emoji = "❌"
                    status = "Poor"
                
                results.append(
                    f"{emoji} **{product_name}** (ID: {product_id})\n"
                    f"   Score: {score}/100 ({grade})\n"
                    f"   Focus Keyword: {focus_keyword}\n"
                    f"   Basic SEO: {analysis.get('basic_seo_score', 0)}/100\n"
                    f"   Additional SEO: {analysis.get('additional_seo_score', 0)}/100\n"
                    f"   Title Readability: {analysis.get('title_readability_score', 0)}/100\n"
                    f"   Content Readability: {analysis.get('content_readability_score', 0)}/100\n"
                )
                
                total_score += score
                analyzed_count += 1
                
            except Exception as e:
                results.append(f"❌ Product {product_id}: Error - {str(e)}")
        
        # Calculate average score
        average_score = round(total_score / analyzed_count) if analyzed_count > 0 else 0
        
        # Format final output
        output = f"🔍 **RankMath SEO Analysis Results**\n"
        output += f"Based on official RankMath 100/100 scoring system\n\n"
        output += f"📊 **Summary:**\n"
        output += f"• Products Analyzed: {analyzed_count}\n"
        output += f"• Average Score: {average_score}/100\n"
        output += f"• Analysis Date: {__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        output += "📋 **Individual Results:**\n\n"
        output += "\n".join(results)
        
        return output
        
    except Exception as e:
        return f"Error in bulk SEO optimization: {str(e)}"
