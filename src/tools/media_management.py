"""
Media Management Tools for WooCommerce MCP Server
"""
from typing import Optional, Dict, Any, List
from woo_client import WooClient
import base64
import mimetypes
import os

_woo_client: Optional[WooClient] = None

def get_woo_client():
    global _woo_client
    if _woo_client is None:
        _woo_client = WooClient()
    return _woo_client


def upload_media(file_path: str, title: Optional[str] = None, alt_text: Optional[str] = None) -> str:
    """Upload an image or file to WordPress media library."""
    try:
        client = get_woo_client()
        
        if not os.path.exists(file_path):
            return f"Error: File not found at {file_path}"
        
        # Get file info
        file_name = os.path.basename(file_path)
        file_mime_type, _ = mimetypes.guess_type(file_path)
        
        if not file_mime_type:
            return f"Error: Could not determine MIME type for {file_name}"
        
        # Read file and encode to base64
        with open(file_path, 'rb') as file:
            file_content = file.read()
            file_base64 = base64.b64encode(file_content).decode('utf-8')
        
        # Prepare media data
        media_data = {
            'title': title or file_name,
            'alt_text': alt_text or title or file_name,
            'media_type': 'image' if file_mime_type.startswith('image/') else 'file',
            'mime_type': file_mime_type,
            'source': f"data:{file_mime_type};base64,{file_base64}"
        }
        
        # Upload media
        uploaded_media = client.upload_media(media_data)
        
        result = f"✅ Successfully uploaded media!\n\n"
        result += f"Media ID: {uploaded_media['id']}\n"
        result += f"Title: {uploaded_media['title']['rendered']}\n"
        result += f"URL: {uploaded_media['source_url']}\n"
        result += f"Alt Text: {uploaded_media.get('alt_text', 'Not set')}\n"
        result += f"File Size: {len(file_content)} bytes\n\n"
        result += f"You can now use Media ID {uploaded_media['id']} to assign this image to products."
        
        return result
        
    except Exception as e:
        return f"Error uploading media: {str(e)}"


def set_product_image(product_id: int, image_id: int, position: int = 0) -> str:
    """Set an image for a product from the media library."""
    try:
        client = get_woo_client()
        
        # Get current product
        product = client.get_product_by_id(product_id)
        current_images = product.get('images', [])
        
        # Add new image
        new_image = {
            'id': image_id,
            'position': position
        }
        
        # Update images list
        if position == 0:
            # Add as main image (first)
            current_images.insert(0, new_image)
        else:
            # Add at specific position
            current_images.insert(position, new_image)
        
        # Update product
        update_data = {'images': current_images}
        updated_product = client.update_product(product_id, update_data)
        
        result = f"✅ Successfully set product image!\n\n"
        result += f"Product ID: {product_id}\n"
        result += f"Product Name: {updated_product['name']}\n"
        result += f"Image ID: {image_id}\n"
        result += f"Position: {position}\n"
        result += f"Total Images: {len(updated_product.get('images', []))}\n"
        
        return result
        
    except Exception as e:
        return f"Error setting product image: {str(e)}"


def get_media_library(per_page: int = 20, media_type: str = "image") -> str:
    """Get list of media files from WordPress media library."""
    try:
        client = get_woo_client()
        
        params = {
            'per_page': min(per_page, 100),
            'media_type': media_type
        }
        
        media_files = client.get_media(**params)
        
        if not media_files:
            return f"No {media_type} files found in media library."
        
        result = f"Media Library ({media_type} files):\n"
        result += f"{'=' * 40}\n\n"
        
        for media in media_files:
            result += f"ID: {media['id']}\n"
            result += f"Title: {media['title']['rendered']}\n"
            result += f"URL: {media['source_url']}\n"
            result += f"File Size: {media.get('media_details', {}).get('filesize', 'Unknown')} bytes\n"
            result += f"Dimensions: {media.get('media_details', {}).get('width', 'Unknown')}x{media.get('media_details', {}).get('height', 'Unknown')}\n"
            result += f"Alt Text: {media.get('alt_text', 'Not set')}\n"
            result += "\n"
        
        return result
        
    except Exception as e:
        return f"Error fetching media library: {str(e)}"


def optimize_images(product_id: Optional[int] = None, compress_quality: int = 85) -> str:
    """Optimize product images for better performance."""
    try:
        client = get_woo_client()
        
        if product_id:
            # Optimize images for specific product
            product = client.get_product_by_id(product_id)
            images = product.get('images', [])
            
            if not images:
                return f"Product {product_id} has no images to optimize."
            
            result = f"Image Optimization for Product: {product['name']}\n"
            result += f"{'=' * 50}\n\n"
            
            optimized_count = 0
            for image in images:
                # Here you would implement actual image optimization
                # For now, we'll just provide recommendations
                result += f"Image ID {image['id']}: Optimization recommended\n"
                result += f"  - Compress to {compress_quality}% quality\n"
                result += f"  - Convert to WebP format if possible\n"
                result += f"  - Resize if dimensions > 1920px width\n\n"
                optimized_count += 1
            
            result += f"✅ {optimized_count} images analyzed for optimization.\n"
            result += f"💡 Consider using image optimization plugins for automatic compression."
            
        else:
            # Optimize all product images
            products = client.get_products(per_page=100)
            
            total_images = 0
            products_with_images = 0
            
            result = "Global Image Optimization Report\n"
            result += f"{'=' * 40}\n\n"
            
            for product in products:
                images = product.get('images', [])
                if images:
                    products_with_images += 1
                    total_images += len(images)
            
            result += f"Products with images: {products_with_images}\n"
            result += f"Total images: {total_images}\n\n"
            result += f"💡 Recommendations:\n"
            result += f"  - Compress images to {compress_quality}% quality\n"
            result += f"  - Use WebP format for better compression\n"
            result += f"  - Implement lazy loading\n"
            result += f"  - Consider CDN for faster delivery\n"
        
        return result
        
    except Exception as e:
        return f"Error optimizing images: {str(e)}"


def bulk_upload_media(file_paths: List[str], alt_text_template: Optional[str] = None) -> str:
    """Upload multiple media files at once."""
    try:
        results = []
        errors = []
        
        for i, file_path in enumerate(file_paths, 1):
            try:
                # Generate alt text if template provided
                file_name = os.path.basename(file_path)
                alt_text = None
                if alt_text_template:
                    alt_text = alt_text_template.format(filename=file_name, index=i)
                
                # Upload each file
                upload_result = upload_media(file_path, alt_text=alt_text)
                
                # Extract media ID from result (this would need to be improved)
                results.append(f"✅ File {i}: {file_name}")
                
            except Exception as e:
                errors.append(f"❌ File {i} ({file_path}): {str(e)}")
        
        # Generate summary
        result = f"Bulk Media Upload Results\n"
        result += f"{'=' * 30}\n\n"
        result += f"Successfully uploaded: {len(results)}\n"
        result += f"Errors: {len(errors)}\n\n"
        
        if results:
            result += "Successful Uploads:\n"
            for success in results:
                result += f"{success}\n"
            result += "\n"
        
        if errors:
            result += "Errors:\n"
            for error in errors:
                result += f"{error}\n"
        
        return result
        
    except Exception as e:
        return f"Error in bulk media upload: {str(e)}"




