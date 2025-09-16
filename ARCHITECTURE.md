# WooCommerce MCP Server - Architecture Overview

## 📁 **File Organization**

The codebase is now organized into logical modules for better maintainability:

```
src/
├── server_new.py              # Main MCP server (organized version)
├── woo_client.py              # WooCommerce API client
├── tools/                     # All MCP tools organized by functionality
│   ├── __init__.py
│   ├── product_management.py  # Product CRUD operations
│   ├── media_management.py    # Media upload and management
│   └── analytics_tools.py     # Analytics and reporting tools
├── prompts/                   # AI prompt templates
│   ├── __init__.py
│   └── content_generation.py  # Content generation prompts
└── resources/                 # MCP resources
    ├── __init__.py
    └── store_resources.py     # Store data resources
```

## 🛠️ **Available Tools**

### **Product Management Tools**
- `get_products_tool` - List products with filtering
- `get_product_by_id_tool` - Get detailed product information
- `create_product_tool` - Create new products
- `update_product_tool` - Update existing products
- `bulk_update_products_tool` - Bulk update multiple products
- `duplicate_product_tool` - Create product duplicates

### **Media Management Tools**
- `upload_media_tool` - Upload images/files to media library
- `set_product_image_tool` - Assign images to products
- `get_media_library_tool` - List media files
- `optimize_images_tool` - Image optimization recommendations
- `bulk_upload_media_tool` - Bulk media upload

### **Analytics Tools**
- `analyze_products_tool` - Product content analysis
- `audit_product_images_tool` - Image SEO audit
- `get_sales_analytics_tool` - Sales performance metrics
- `inventory_alerts_tool` - Stock level monitoring
- `performance_dashboard_tool` - Comprehensive dashboard

## 🤖 **Available Prompts**

### **Content Generation Prompts**
- `generate_product_description_prompt_tool` - Detailed product descriptions
- `generate_short_description_prompt_tool` - Short product descriptions
- `generate_seo_metadata_prompt_tool` - SEO titles and meta descriptions
- `analyze_store_prompt_tool` - Store analysis for AI consultation
- `bulk_generate_seo_prompt_tool` - Bulk SEO metadata generation

## 📊 **Available Resources**

### **Store Resources**
- `woo://store/stats` - Store statistics and optimization insights
- `woo://store/catalog` - Product catalog overview
- `woo://store/audit` - Content audit report
- `woo://store/metrics` - Performance metrics and KPIs

## 🚀 **Key Improvements**

### **1. Better Organization**
- Separated concerns into logical modules
- Clear file structure for easy navigation
- Modular design for easier maintenance

### **2. New Functionality**
- **Product Creation**: Complete product creation workflow
- **Media Management**: Upload and manage product images
- **Bulk Operations**: Efficient batch processing
- **Advanced Analytics**: Comprehensive reporting tools

### **3. Enhanced Prompts**
- **Template-based**: Structured prompts for consistent output
- **Product-specific**: Tailored prompts for different product types
- **SEO-focused**: Specialized SEO content generation
- **Arabic Support**: Optimized for Egyptian Arabic content

### **4. Improved WooClient**
- **Media Upload**: Support for file uploads
- **Order Management**: Basic order retrieval
- **Extended API**: Additional WooCommerce endpoints

## 📋 **Usage Examples**

### **Creating a Product with Full Workflow**

```python
# 1. Generate content using prompts
description_prompt = generate_product_description_prompt_tool(
    product_name="HP ZBook Power G7",
    product_type="laptop",
    specifications={
        "processor": "Intel Core i7-10750H",
        "graphics": "NVIDIA Quadro T1000",
        "ram": "16GB DDR4",
        "storage": "512GB SSD"
    }
)

# 2. Upload product image
media_result = upload_media_tool(
    file_path="/path/to/product/image.jpg",
    title="HP ZBook Power G7 - Main Image",
    alt_text="HP ZBook Power G7 laptop workstation"
)

# 3. Create product
product_result = create_product_tool(
    name="HP ZBook Power G7",
    description="[Generated HTML description]",
    short_description="[Generated short description]",
    regular_price="2500.00",
    status="published",
    meta_title="HP ZBook Power G7 - حاسوب محمول احترافي",
    meta_description="اكتشف HP ZBook Power G7 مع معالج Intel Core i7 وكارت NVIDIA Quadro"
)

# 4. Set product image
set_product_image_tool(product_id=123, image_id=456)
```

### **Bulk Operations**

```python
# Bulk update products
updates = [
    {
        "product_id": 123,
        "description": "New description",
        "meta_title": "New SEO title"
    },
    {
        "product_id": 124,
        "price": "1999.00",
        "status": "published"
    }
]
bulk_update_products_tool(updates)
```

### **Analytics and Reporting**

```python
# Get comprehensive store analysis
store_analysis = analyze_store_prompt_tool(include_products=True)

# Check inventory levels
inventory_check = inventory_alerts_tool(threshold=5)

# Performance dashboard
dashboard = performance_dashboard_tool()
```

## 🔧 **Configuration**

Update your Cursor MCP configuration to use the new organized server:

```json
{
  "mcpServers": {
    "woocommerce": {
      "command": "/media/saif/brain/Projects/Woo MCP/.venv/bin/python",
      "args": ["/media/saif/brain/Projects/Woo MCP/src/server_new.py"],
      "cwd": "/media/saif/brain/Projects/Woo MCP"
    }
  }
}
```

## 🎯 **Next Steps**

1. **Test the new server** with your WooCommerce store
2. **Create the HP ZBook Power G7 product** using the new tools
3. **Explore the enhanced functionality** for your specific needs
4. **Customize prompts** for your content style
5. **Set up automation workflows** using bulk operations

The new architecture provides a solid foundation for advanced WooCommerce management directly from Cursor!




