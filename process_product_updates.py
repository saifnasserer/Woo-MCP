
import os
import sys
import requests
import logging

# Add src directory to path
current_dir = os.path.dirname(os.path.abspath(__file__))
src_dir = os.path.join(current_dir, 'src')
sys.path.append(src_dir)

from tools.image_management import upload_resized_product_images, set_product_images

# URLs
# Dell Latitude 5420 (ID 13070)
URL_5420 = "https://c1.neweggimages.com/ProductImage/V0F3D2302210GLNKSA5.jpg"

# Dell Precision 7510 (ID 10474) - Candidate URLs
URLS_7510 = [
    # Clean Dell URL
    "https://i.dell.com/sites/csimages/Banner_Imagery/all/Precision_7510_Disclaimer_Banner.png",
    # Another Dell structure
    "https://i.dell.com/is/image/DellContent/content/dam/global-site-design/product_images/dell_client_products/notebooks/precision_workstations/15_7510/pdp/precision-15-7510-pdp-mod-hero.jpg",
     # Notebookcheck (often stable)
    "https://www.notebookcheck.net/fileadmin/Notebooks/Dell/Precision_7510/gehaeuse_4_von_4.jpg",
    # Parts People
    "https://www.parts-people.com/images/products/7510.jpg"
]

def download_image(url, filename):
    print(f"Attempting to download {url}...")
    try:
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}
        response = requests.get(url, headers=headers, timeout=15)
        if response.status_code == 200:
            with open(filename, 'wb') as f:
                f.write(response.content)
            print(f"✅ Downloaded to {filename}")
            return True
        else:
            print(f"❌ Failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Error: {e}")
    return False

def process_product(product_id, image_url_list, product_name):
    print(f"\nProcessing {product_name} (ID: {product_id})...")
    
    # Try to download first successful image
    downloaded_path = None
    
    # Handle single string or list
    urls = image_url_list if isinstance(image_url_list, list) else [image_url_list]
    
    for url in urls:
        temp_filename = f"temp_{product_id}.jpg"
        if download_image(url, temp_filename):
            downloaded_path = temp_filename
            break
            
    if not downloaded_path:
        print(f"⚠️ Failed to download any images for {product_name}")
        return

    try:
        # Upload and Resize
        print("Uploading and Resizing...")
        result = upload_resized_product_images(
            image_sources=[downloaded_path],
            product_name=product_name,
            resize_to_square=True,
            square_size=1080,
            background_color="white"
        )
        
        if result['success'] and result['uploaded_images']:
            uploaded_img = result['uploaded_images'][0]
            image_id = uploaded_img['image_id']
            print(f"✅ Image Uploaded: ID {image_id}")
            
            # Set as Product Image
            set_res = set_product_images(
                product_id=product_id,
                featured_image_id=image_id,
                gallery_image_ids=[image_id]
            )
            
            if set_res['success']:
                print(f"✅ Product Updated Successfully!")
            else:
                print(f"❌ Failed to set product image: {set_res.get('error')}")
        else:
             print(f"❌ Upload/Resize failed: {result.get('error')}")
             if result.get('failed_uploads'):
                 print(f"  Details: {result['failed_uploads']}")

    except Exception as e:
        print(f"❌ Processing Error: {e}")
    finally:
        # Cleanup
        if downloaded_path and os.path.exists(downloaded_path):
            os.remove(downloaded_path)

def main():
    print("Starting Phase 2 Update: Images for 5420 & 7510")
    
    # Process 5420
    process_product(13070, URL_5420, "Dell Latitude 5420")
    
    # Process 7510
    process_product(10474, URLS_7510, "Dell Precision 7510")
    
    print("\nDone.")

if __name__ == "__main__":
    main()
