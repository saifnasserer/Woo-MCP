
# 📝 Product Creation Prompt Guide

When adding a new product, follow this exact workflow to ensure high-quality product data generation and WooCommerce integration.
Use the following style of prompt with the product name:

```
Let's add a new product: Dell Precision 5540
```

## 🎯 Goal

Generate **structured product data** for WooCommerce including:

1. **Short description** (HTML table format)
2. **Long description** (detailed HTML sections)
3. **Main product image link** (high-quality official image)
4. **Perform tool call** with the collected data

---

## 📋 Step-by-Step Instructions

### 1️⃣ Collect Product Specifications

* Search the web for the **exact model** mentioned in the prompt.
* If the product comes in multiple configurations (CPU, GPU, etc.):

  * Prioritize the version that matches what is explicitly mentioned in the prompt.
  * If no specific configuration is mentioned, list **all available options** for CPU, GPU, RAM, and storage clearly.

---

### 2️⃣ Generate **Short Description**

Use this HTML format:

```html
<div></div>
<div style="padding: 25px; margin-bottom: 25px; border-radius: 10px;">
<table style="width: 100%; font-size: 18px; margin-top: 10px; border-collapse: collapse; text-align: left; color: #000;">
<tbody>
<tr>
<td style="padding: 12px; border: 1px solid #dddddd; text-align: left; color: #000;">Intel Xeon E-2176M (تردد يصل إلى 4.4GHz)</td>
<td style="padding: 12px; border: 1px solid #dddddd; text-align: left; color: #000;"><strong>المعالج</strong></td>
</tr>
<tr>
<td style="padding: 12px; border: 1px solid #dddddd; text-align: left; color: #000;">NVIDIA Quadro P1000 (4 جيجابايت GDDR5)</td>
<td style="padding: 12px; border: 1px solid #dddddd; text-align: left; color: #000;"><strong>كرت الشاشة</strong></td>
</tr>
<tr>
<td style="padding: 12px; border: 1px solid #dddddd; text-align: left; color: #000;">15.6 بوصة FHD (1920 × 1080) تدعم اللمس</td>
<td style="padding: 12px; border: 1px solid #dddddd; text-align: left; color: #000;"><strong>الشاشة</strong></td>
</tr>
</tbody>
</table>
<p style="color: #000;">[اكتب هنا وصف مختصر بالعربية يشرح فئة الجهاز واستخدامه المثالي، مثل كونه مناسب للمصممين، المهندسين، أو المطورين]</p>
</div>
```

* Replace **CPU / GPU / Display** with actual specs from the search result.
* If there are multiple options for CPU/GPU, list them all in the table (one per row).

---

### 3️⃣ Generate **Long Description**

Use this structure and update the specs from your search results:

* **Processor Section**
* **GPU Section**
* **RAM Section** (mention max supported capacity and number of slots)
* **Storage Section** (mention max supported capacity and number of M.2/SATA slots)
* **Display Section** (mention available display types if multiple exist)
* **Battery Section** (⚠ do not mention exact number of hours or cell count, just say it is reliable for professional use)
* **Dimensions & Weight**
* **Ports & Connectivity** (list all ports + WiFi + Bluetooth options)
* **OS Section** (mention that OS can be Windows/Linux, pre-installed per request)

Example structure:

```html
<!-- المعالج -->
<div style="background-color: #e6f0fa; padding: 25px; margin-bottom: 20px; border-radius: 12px; border: 1px solid #cbddee;">
<h3 style="font-size: 20px; font-weight: bold; margin-bottom: 10px; color: #004080;">المعالج</h3>
<p style="font-size: 18px;">• Intel Xeon E-2176M – 6 أنوية / 12 خيط – تردد بين 2.7-4.4 GHz – كاش 12 MB</p>
</div>

<!-- كارت الشاشة -->
<div style="background-color: #e6f0fa; padding: 25px; margin-bottom: 20px; border-radius: 12px; border: 1px solid #cbddee;">
<h3 style="font-size: 20px; font-weight: bold; margin-bottom: 10px; color: #004080;">كارت الشاشة</h3>
<p style="font-size: 18px;">NVIDIA Quadro P1000 – 4GB GDDR5 – مناسب لتطبيقات التصميم الاحترافي والهندسي مثل SolidWorks / AutoCAD / Maya</p>
</div>

<!-- الرام -->
<div style="background-color: #fefefe; padding: 25px; margin-bottom: 20px; border-radius: 12px; border: 1px solid #ddd;">
<h3 style="font-size: 20px; font-weight: bold; margin-bottom: 10px; color: #333;">الرام</h3>
<p style="font-size: 18px;">16 GB DDR4-2666MHz – يدعم حتى 64 GB – 2 × SO-DIMM slots – يدعم ECC عند استخدام Xeon</p>
</div>

<!-- التخزين -->
<div style="background-color: #fefefe; padding: 25px; margin-bottom: 20px; border-radius: 12px; border: 1px solid #ddd;">
<h3 style="font-size: 20px; font-weight: bold; margin-bottom: 10px; color: #333;">التخزين</h3>
<p style="font-size: 18px;">512 GB PCIe NVMe SSD – دعم فتحتين M.2 – سعة قصوى 2 TB ×2</p>
</div>

<!-- الشاشة -->
<div style="background-color: #e6f0fa; padding: 25px; margin-bottom: 20px; border-radius: 12px; border: 1px solid #cbddee;">
<h3 style="font-size: 20px; font-weight: bold; margin-bottom: 10px; color: #004080;">الشاشة</h3>
<p style="font-size: 18px;">15.6 بوصة – شاشة FHD أو 4K حسب التكوين – خيارات لمس ودعم 100% AdobeRGB</p>
</div>

<!-- البطارية -->
<div style="background-color: #e6f0fa; padding: 25px; margin-bottom: 20px; border-radius: 12px; border: 1px solid #cbddee;">
<h3 style="font-size: 20px; font-weight: bold; margin-bottom: 10px; color: #004080;">البطارية</h3>
<p style="font-size: 18px;">بطارية ليثيوم بوليمر – أداء موثوق يدوم لفترات عمل طويلة</p>
</div>

<!-- الوزن والأبعاد -->
<div style="background-color: #fefefe; padding: 25px; margin-bottom: 20px; border-radius: 12px; border: 1px solid #ddd;">
<h3 style="font-size: 20px; font-weight: bold; margin-bottom: 10px; color: #333;">الوزن والأبعاد</h3>
<p style="font-size: 18px;">360 × 254 × 20.4 مم – الوزن 2.2 كجم تقريبًا</p>
</div>

<!-- المداخل والمخارج -->
<div style="background-color: #f6fff5; padding: 25px; margin-bottom: 20px; border-radius: 12px; border: 1px solid #cde8cd;">
<h3 style="font-size: 20px; font-weight: bold; margin-bottom: 10px; color: #2e7d32;">المداخل والمخارج</h3>
<ul style="font-size: 18px; padding-left: 20px; margin: 0;">
<li>2 × USB-C Thunderbolt 3</li>
<li>1 × USB-A 3.1 Gen 1</li>
<li>1 × HDMI 2.0</li>
<li>SD Card Reader</li>
<li>Wi-Fi 6 / Bluetooth 5.0</li>
</ul>
</div>

<!-- نظام التشغيل -->
<div style="background-color: #fefefe; padding: 25px; margin-bottom: 20px; border-radius: 12px; border: 1px solid #ddd;">
<h3 style="font-size: 20px; font-weight: bold; margin-bottom: 10px; color: #333;">نظام التشغيل</h3>
<p style="font-size: 18px;">Windows أو Linux حسب الطلب مع خدمة إعداد الجهاز قبل التسليم</p>
</div>
```

---

### 4️⃣ Find Main Product Image

* if a local image if provided excute this command then use it : "❯ convert "image-name.extention" -resize 1080x1080 -background white -gravity center -extent 1080x1080 "model-name".jpg"

---
5 set category

* set the category product based on the model name u have these categories : hp , dell , lenovo , ,microsoft , down 10 , down 20 , down 30 , up 30 u need to add it to two categories 1- based on the model 2- based on the price 

### 5️6 Perform Tool Call to craete the product

After collecting **short desc, long desc, and image link**, perform the tool call to create the product in WooCommerce with this data and the folw the tool use normally which is :
📋 Phase 1: Initialization & Data Preparation
Step 2: WooCommerce Client Initialization
Step 3: Build Core Product Data
Step 4: Add Optional Fields
Step 5: SEO Metadata Construction
Step 6: WooCommerce API Call
Step 7: Image Upload Decision
Step 8: Image Processing Loop

.
### 7 Perform Tool Call to craete the product
 make sure the SEO is correctly set 

 