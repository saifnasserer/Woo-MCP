# 📝 Product Variations Prompt Guide

When creating product variations for WooCommerce, follow this exact workflow to ensure correct pricing and proper variation setup.

## 🎯 Goal

Generate **structured variation data** for WooCommerce including:

1. **Attribute combinations** (RAM, Storage, Color, etc.)
2. **Pricing rules** (base price + attribute pricing)
3. **SKU generation** (automatic SKU creation)
4. **Stock management** (quantity and status)
5. **Perform tool call** with the collected data

---

## 📋 Step-by-Step Instructions

### 1️⃣ Understand Variation Structure

**Product Variations in WooCommerce:**
- A **variable product** has multiple **variations**
- Each variation has **specific attributes** (RAM: 16GB, Storage: 512GB)
- Each variation has **its own price** (base + attribute pricing)
- Each variation has **its own SKU** and **stock**

**Example:**
```
Product: Dell Precision 5540
├── Variation 1: RAM 8GB + Storage 256GB = $3,300
├── Variation 2: RAM 8GB + Storage 512GB = $4,000  
├── Variation 3: RAM 16GB + Storage 256GB = $3,800
└── Variation 4: RAM 16GB + Storage 512GB = $4,500
```

---

### 2️⃣ Define Attribute Combinations

Based on the `variations` file, create all possible combinations:

**Available Options:**
- **RAM**: 8GB, 16GB, 32GB
- **Storage**: 256GB, 512GB, 1TB

**All Combinations:**
```python
attribute_combinations = [
    {"RAM": "8GB", "Storage": "256GB"},
    {"RAM": "8GB", "Storage": "512GB"},
    {"RAM": "8GB", "Storage": "1TB"},
    {"RAM": "16GB", "Storage": "256GB"},
    {"RAM": "16GB", "Storage": "512GB"},
    {"RAM": "16GB", "Storage": "1TB"},
    {"RAM": "32GB", "Storage": "256GB"},
    {"RAM": "32GB", "Storage": "512GB"},
    {"RAM": "32GB", "Storage": "1TB"}
]
```

---

### 3️⃣ Define Pricing Rules

Based on the `variations` file pricing:

**RAM Pricing:**
- 8GB: +$500
- 16GB: +$1,000  
- 32GB: +$2,000

**Storage Pricing:**
- 256GB: +$800
- 512GB: +$1,500
- 1TB: +$2,500

**Pricing Rules Format:**
```python
pricing_rules = {
    # RAM pricing
    "RAM:8GB": "500",
    "RAM:16GB": "1000", 
    "RAM:32GB": "2000",
    
    # Storage pricing
    "Storage:256GB": "800",
    "Storage:512GB": "1500",
    "Storage:1TB": "2500"
}
```

---

### 4️⃣ Calculate Expected Prices

**Base Price**: $2,000

**Price Calculation Examples:**
- 8GB + 256GB = 2000 + 500 + 800 = **$3,300**
- 8GB + 512GB = 2000 + 500 + 1500 = **$4,000**
- 8GB + 1TB = 2000 + 500 + 2500 = **$5,000**
- 16GB + 256GB = 2000 + 1000 + 800 = **$3,800**
- 16GB + 512GB = 2000 + 1000 + 1500 = **$4,500**
- 16GB + 1TB = 2000 + 1000 + 2500 = **$5,500**
- 32GB + 256GB = 2000 + 2000 + 800 = **$4,800**
- 32GB + 512GB = 2000 + 2000 + 1500 = **$5,500**
- 32GB + 1TB = 2000 + 2000 + 2500 = **$6,500**

---

### 5️⃣ Perform Tool Call

Use the **enhanced variation tool** with correct parameters:

```python
create_variations_with_pricing_rules_tool(
    product_id=123,
    attribute_combinations=[
        {"RAM": "8GB", "Storage": "256GB"},
        {"RAM": "8GB", "Storage": "512GB"},
        {"RAM": "8GB", "Storage": "1TB"},
        {"RAM": "16GB", "Storage": "256GB"},
        {"RAM": "16GB", "Storage": "512GB"},
        {"RAM": "16GB", "Storage": "1TB"},
        {"RAM": "32GB", "Storage": "256GB"},
        {"RAM": "32GB", "Storage": "512GB"},
        {"RAM": "32GB", "Storage": "1TB"}
    ],
    base_price="2000",
    pricing_rules={
        "RAM:8GB": "500",
        "RAM:16GB": "1000", 
        "RAM:32GB": "2000",
        "Storage:256GB": "800",
        "Storage:512GB": "1500",
        "Storage:1TB": "2500"
    },
    sku_prefix="LAPTOP",
    stock_status="instock",
    stock_quantity=10
)
```

---

## 🔧 Tool Parameters Explained

### **Required Parameters:**
- **`product_id`**: The variable product ID (must have attributes set up)
- **`attribute_combinations`**: List of all attribute combinations
- **`base_price`**: Base price for the product
- **`pricing_rules`**: Dictionary with attribute pricing rules

### **Optional Parameters:**
- **`sku_prefix`**: Prefix for automatic SKU generation (e.g., "LAPTOP-8GB-256GB")
- **`stock_status`**: "instock", "outofstock", "onbackorder"
- **`stock_quantity`**: Number of items in stock

---

## 📊 Expected Results

**Successful Creation:**
```
🎉 **Enhanced Variation Creation Results**

Product ID: 123
Base Price: 2000
Successful creations: 9
Errors: 0

**Created Variations:**
✅ Created variation ID 456 - {'RAM': '8GB', 'Storage': '256GB'} - Price: 3300
✅ Created variation ID 457 - {'RAM': '8GB', 'Storage': '512GB'} - Price: 4000
✅ Created variation ID 458 - {'RAM': '8GB', 'Storage': '1TB'} - Price: 5000
✅ Created variation ID 459 - {'RAM': '16GB', 'Storage': '256GB'} - Price: 3800
✅ Created variation ID 460 - {'RAM': '16GB', 'Storage': '512GB'} - Price: 4500
✅ Created variation ID 461 - {'RAM': '16GB', 'Storage': '1TB'} - Price: 5500
✅ Created variation ID 462 - {'RAM': '32GB', 'Storage': '256GB'} - Price: 4800
✅ Created variation ID 463 - {'RAM': '32GB', 'Storage': '512GB'} - Price: 5500
✅ Created variation ID 464 - {'RAM': '32GB', 'Storage': '1TB'} - Price: 6500
```

---

## ⚠️ Common Issues & Solutions

### **Issue 1: "No attributes found"**
**Solution**: Ensure the product has attributes set up first:
1. Go to WooCommerce → Products → [Product] → Attributes
2. Add attributes: RAM, Storage, etc.
3. Set attribute terms: 8GB, 16GB, 32GB for RAM
4. Save attributes

### **Issue 2: "Price mismatch"**
**Solution**: Check pricing rules format:
- Use exact format: `"RAM:16GB": "1000"`
- Ensure prices are strings: `"1000"` not `1000`
- Check attribute names match exactly

### **Issue 3: "Attribute not found"**
**Solution**: Verify attribute names:
- Check WooCommerce product attributes
- Ensure names match exactly (case-sensitive)
- Use exact attribute names from WooCommerce

---

## 🎯 Best Practices

### **1. Attribute Setup**
- Create attributes in WooCommerce first
- Use descriptive names: "RAM", "Storage", "Color"
- Set attribute terms: "8GB", "16GB", "32GB"

### **2. Pricing Rules**
- Use consistent format: `"Attribute:Value": "Price"`
- Prices as strings: `"1000"` not `1000`
- Test with simple combinations first

### **3. SKU Generation**
- Use meaningful prefixes: "LAPTOP", "PHONE", "TABLET"
- Automatic format: `PREFIX-ATTR1-VALUE1-ATTR2-VALUE2`
- Example: `LAPTOP-8GB-256GB`

### **4. Stock Management**
- Set appropriate stock quantities
- Use "instock" for available items
- Consider "onbackorder" for pre-orders

---

## 📋 Complete Example Workflow

### **Step 1: Product Setup**
```
1. Create variable product in WooCommerce
2. Add attributes: RAM, Storage
3. Set attribute terms for each
4. Note the product ID
```

### **Step 2: Define Variations**
```python
# All possible combinations
combinations = [
    {"RAM": "8GB", "Storage": "256GB"},
    {"RAM": "8GB", "Storage": "512GB"},
    {"RAM": "8GB", "Storage": "1TB"},
    {"RAM": "16GB", "Storage": "256GB"},
    {"RAM": "16GB", "Storage": "512GB"},
    {"RAM": "16GB", "Storage": "1TB"},
    {"RAM": "32GB", "Storage": "256GB"},
    {"RAM": "32GB", "Storage": "512GB"},
    {"RAM": "32GB", "Storage": "1TB"}
]
```

### **Step 3: Set Pricing Rules**
```python
# Based on variations file
pricing_rules = {
    "RAM:8GB": "500",
    "RAM:16GB": "1000", 
    "RAM:32GB": "2000",
    "Storage:256GB": "800",
    "Storage:512GB": "1500",
    "Storage:1TB": "2500"
}
```

### **Step 4: Execute Tool**
```python
create_variations_with_pricing_rules_tool(
    product_id=123,
    attribute_combinations=combinations,
    base_price="2000",
    pricing_rules=pricing_rules,
    sku_prefix="LAPTOP",
    stock_status="instock",
    stock_quantity=10
)
```

### **Step 5: Verify Results**
- Check WooCommerce product page
- Verify all variations created
- Check prices are correct
- Verify SKUs are generated
- Test stock quantities

---

## 🚀 Advanced Usage

### **Multiple Attribute Types**
```python
# Color + Size + Material
combinations = [
    {"Color": "Red", "Size": "Small", "Material": "Cotton"},
    {"Color": "Blue", "Size": "Large", "Material": "Polyester"}
]

pricing_rules = {
    "Color:Red": "0",
    "Color:Blue": "50",
    "Size:Small": "0", 
    "Size:Large": "100",
    "Material:Cotton": "0",
    "Material:Polyester": "25"
}
```

### **Complex Pricing**
```python
# Base + RAM + Storage + GPU
pricing_rules = {
    "RAM:8GB": "500",
    "RAM:16GB": "1000",
    "Storage:256GB": "800", 
    "Storage:512GB": "1500",
    "GPU:GTX": "200",
    "GPU:RTX": "500"
}
```

This guide ensures correct variation creation with proper pricing based on the WooCommerce REST API v3 documentation.





