# 🔧 Variation Troubleshooting Guide

## 🚨 **Common Issues & Solutions**

### **Issue 1: Attributes Not Set Correctly**
**Problem**: Variations are created but only show one attribute (e.g., only Storage, missing RAM)

**Root Causes**:
- Attribute names don't match exactly between product and variation creation
- Case sensitivity issues
- Attribute ID lookup failures
- WooCommerce API format issues

**Solutions**:

#### **Step 1: Debug Product Attributes**
```python
debug_product_attributes_tool(product_id=123)
```
This will show you:
- Available attribute IDs, names, and slugs
- Which attributes are configured for variations
- Exact attribute names to use

#### **Step 2: Use Correct Attribute Names**
Based on the debug output, use the exact attribute names:
```python
# ❌ Wrong - if attributes are named differently
{"RAM": "8GB", "Storage": "256GB"}

# ✅ Correct - use exact names from debug output
{"رام": "8 جيجا", "مساحة الهارد": "256 جيجا"}
```

#### **Step 3: Test with Single Attribute First**
```python
create_variations_with_correct_pricing_tool(
    product_id=123,
    attribute_combinations=[{"رام": "8 جيجا"}],
    base_price="16500",
    pricing_rules={"رام:8 جيجا": "500"}
)
```

### **Issue 2: Pricing Not Applied Correctly**
**Problem**: Variations created but prices are wrong or not applied

**Solutions**:

#### **Check Pricing Rules Format**
```python
# ✅ Correct format
pricing_rules = {
    "رام:8 جيجا": "500",      # Individual attribute pricing
    "رام:16 جيجا": "1000",
    "مساحة الهارد:256 جيجا": "800",
    "مساحة الهارد:512 جيجا": "1500"
}
```

#### **Verify Base Price**
```python
# Make sure base_price is a string
base_price = "16500"  # ✅ Correct
base_price = 16500    # ❌ Wrong - should be string
```

### **Issue 3: Multiple Attributes Not Working**
**Problem**: Can only set one attribute per variation

**Solutions**:

#### **Use Proper Attribute Combination Format**
```python
attribute_combinations = [
    {"رام": "8 جيجا", "مساحة الهارد": "256 جيجا"},
    {"رام": "8 جيجا", "مساحة الهارد": "512 جيجا"},
    {"رام": "16 جيجا", "مساحة الهارد": "256 جيجا"},
    {"رام": "16 جيجا", "مساحة الهارد": "512 جيجا"}
]
```

#### **Ensure Both Attributes Exist**
Run debug first to confirm both attributes are available:
```python
debug_product_attributes_tool(product_id=123)
```

### **Issue 4: Variations Created But Not Visible**
**Problem**: Variations exist but don't show on frontend

**Solutions**:

#### **Check Product Type**
- Product must be "variable" type
- Attributes must be set to "Used for variations"

#### **Check Attribute Configuration**
```python
# Attributes must have:
# - variation: true
# - visible: true (usually)
# - Proper options set
```

## 🛠️ **Step-by-Step Fix Process**

### **Step 1: Debug the Product**
```python
debug_product_attributes_tool(product_id=123)
```

### **Step 2: Check Product Type**
```python
get_product_by_id_tool(product_id=123)
# Look for: "type": "variable"
```

### **Step 3: Test Single Attribute**
```python
create_variations_with_correct_pricing_tool(
    product_id=123,
    attribute_combinations=[{"رام": "8 جيجا"}],
    base_price="16500",
    pricing_rules={"رام:8 جيجا": "500"}
)
```

### **Step 4: Test Multiple Attributes**
```python
create_variations_with_correct_pricing_tool(
    product_id=123,
    attribute_combinations=[
        {"رام": "8 جيجا", "مساحة الهارد": "256 جيجا"},
        {"رام": "16 جيجا", "مساحة الهارد": "512 جيجا"}
    ],
    base_price="16500",
    pricing_rules={
        "رام:8 جيجا": "500",
        "رام:16 جيجا": "1000",
        "مساحة الهارد:256 جيجا": "800",
        "مساحة الهارد:512 جيجا": "1500"
    }
)
```

### **Step 5: Verify Results**
```python
get_variations_tool(product_id=123)
```

## 🔍 **Debugging Commands**

### **Check Product Attributes**
```python
debug_product_attributes_tool(product_id=123)
```

### **List All Variations**
```python
get_variations_tool(product_id=123, per_page=50)
```

### **Check Specific Variation**
```python
get_variation_by_id_tool(product_id=123, variation_id=456)
```

### **Update Existing Variation**
```python
update_variation_tool(
    product_id=123,
    variation_id=456,
    regular_price="17000",
    attributes=[
        {"id": 1, "name": "رام", "option": "8 جيجا"},
        {"id": 2, "name": "مساحة الهارد", "option": "256 جيجا"}
    ]
)
```

## 📋 **Best Practices**

### **1. Always Debug First**
```python
debug_product_attributes_tool(product_id=123)
```

### **2. Use Exact Attribute Names**
- Copy names exactly from debug output
- Pay attention to case sensitivity
- Use Arabic names if that's what's configured

### **3. Test Incrementally**
- Start with single attribute
- Add second attribute
- Test pricing rules

### **4. Verify Results**
- Check variations list
- Check individual variation details
- Test on frontend

### **5. Handle Errors Gracefully**
- Read error messages carefully
- Check attribute names match
- Verify pricing rules format

## 🚀 **Quick Fix Template**

```python
# 1. Debug the product
debug_product_attributes_tool(product_id=YOUR_PRODUCT_ID)

# 2. Create variations with correct names
create_variations_with_correct_pricing_tool(
    product_id=YOUR_PRODUCT_ID,
    attribute_combinations=[
        {"ATTRIBUTE_1": "VALUE_1", "ATTRIBUTE_2": "VALUE_2"}
    ],
    base_price="YOUR_BASE_PRICE",
    pricing_rules={
        "ATTRIBUTE_1:VALUE_1": "PRICE_1",
        "ATTRIBUTE_2:VALUE_2": "PRICE_2"
    }
)

# 3. Verify results
get_variations_tool(product_id=YOUR_PRODUCT_ID)
```

## ⚠️ **Common Mistakes**

1. **Wrong Attribute Names**: Using English names when Arabic are configured
2. **Case Sensitivity**: "RAM" vs "رام" vs "رام"
3. **Pricing Format**: Using numbers instead of strings for prices
4. **Missing Attributes**: Not checking if attributes exist first
5. **API Format**: Not following WooCommerce REST API v3 format

## 🎯 **Success Indicators**

✅ **Variations show both attributes in admin**  
✅ **Pricing is calculated correctly**  
✅ **Variations appear on frontend**  
✅ **Customers can select both attributes**  
✅ **Prices update based on selections**

---

**Need Help?** Use the debug tools first, then test with single attributes before moving to multiple attributes!




