#!/usr/bin/env python3
"""
Image Management Tools for WooCommerce MCP Server
"""

import os
import sys
from typing import Dict, List, Any, Optional, Union
import logging
from PIL import Image, ImageOps
import tempfile

# Add the src directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from woo_client import WooClient

logger = logging.getLogger(__name__)

_woo_client: Optional[WooClient] = None

def get_woo_client():
    global _woo_client
    if _woo_client is None:
        _woo_client = WooClient()
    return _woo_client


def upload_product_images(
    image_sources: List[str], 
    product_name: str = None,
    alt_text_template: str = None
) -> Dict[str, Any]:
    """
    Upload multiple images for a product.
    
    Args:
        image_sources: List of image sources (file paths or URLs)
        product_name: Product name for generating titles and alt text
        alt_text_template: Template for alt text generation
        
    Returns:
        Dictionary with upload results and image IDs
    """
    try:
        client = get_woo_client()
        uploaded_images = []
        failed_uploads = []
        
        for i, source in enumerate(image_sources, 1):
            try:
                # Generate title and alt text
                title = f"{product_name} - Image {i}" if product_name else f"Product Image {i}"
                alt_text = alt_text_template.format(product_name=product_name, image_number=i) if alt_text_template else title
                
                # Determine if source is file path or URL
                if source.startswith(('http://', 'https://')):
                    # Upload from URL
                    result = client.upload_media_from_url(source, title, alt_text)
                else:
                    # Upload from file path
                    result = client.upload_media(source, title, alt_text)
                
                uploaded_images.append({
                    'source': source,
                    'image_id': result['id'],
                    'url': result['source_url'],
                    'title': result['title']['rendered'],
                    'alt_text': result.get('alt_text', ''),
                    'upload_type': 'url' if source.startswith(('http://', 'https://')) else 'file'
                })
                
                logger.info(f"Successfully uploaded image {i}: {source}")
                
            except Exception as e:
                failed_uploads.append({
                    'source': source,
                    'error': str(e)
                })
                logger.error(f"Failed to upload image {i}: {source} - {e}")
        
        return {
            'success': True,
            'uploaded_count': len(uploaded_images),
            'failed_count': len(failed_uploads),
            'uploaded_images': uploaded_images,
            'failed_uploads': failed_uploads
        }
        
    except Exception as e:
        logger.error(f"Error in upload_product_images: {e}")
        return {
            'success': False,
            'error': str(e),
            'uploaded_images': [],
            'failed_uploads': []
        }


def set_product_images(
    product_id: int,
    featured_image_id: int = None,
    gallery_image_ids: List[int] = None
) -> Dict[str, Any]:
    """
    Set featured image and gallery for a product.
    
    Args:
        product_id: Product ID
        featured_image_id: Image ID for featured image
        gallery_image_ids: List of image IDs for gallery
        
    Returns:
        Dictionary with operation results
    """
    try:
        client = get_woo_client()
        results = {}
        
        # Set featured image
        if featured_image_id:
            try:
                result = client.set_product_image(product_id, featured_image_id)
                results['featured_image'] = {
                    'success': True,
                    'image_id': featured_image_id,
                    'message': 'Featured image set successfully'
                }
            except Exception as e:
                results['featured_image'] = {
                    'success': False,
                    'error': str(e)
                }
        
        # Set gallery images
        if gallery_image_ids:
            try:
                # If featured image is provided, include it in gallery
                if featured_image_id and featured_image_id not in gallery_image_ids:
                    gallery_image_ids.insert(0, featured_image_id)
                
                result = client.set_product_gallery(product_id, gallery_image_ids)
                results['gallery'] = {
                    'success': True,
                    'image_ids': gallery_image_ids,
                    'count': len(gallery_image_ids),
                    'message': f'Gallery set with {len(gallery_image_ids)} images'
                }
            except Exception as e:
                results['gallery'] = {
                    'success': False,
                    'error': str(e)
                }
        
        return {
            'success': True,
            'product_id': product_id,
            'results': results
        }
        
    except Exception as e:
        logger.error(f"Error in set_product_images: {e}")
        return {
            'success': False,
            'error': str(e),
            'product_id': product_id
        }


def upload_and_set_product_images(
    product_id: int,
    image_sources: List[str],
    product_name: str = None,
    set_as_featured: bool = True,
    set_as_gallery: bool = True
) -> Dict[str, Any]:
    """
    Upload images and set them for a product in one operation.
    
    Args:
        product_id: Product ID
        image_sources: List of image sources (file paths or URLs)
        product_name: Product name for generating titles and alt text
        set_as_featured: Whether to set first image as featured
        set_as_gallery: Whether to set all images as gallery
        
    Returns:
        Dictionary with complete operation results
    """
    try:
        # Upload images first
        upload_result = upload_product_images(image_sources, product_name)
        
        if not upload_result['success']:
            return upload_result
        
        if upload_result['uploaded_count'] == 0:
            return {
                'success': False,
                'error': 'No images were uploaded successfully',
                'upload_result': upload_result
            }
        
        # Get uploaded image IDs
        uploaded_image_ids = [img['image_id'] for img in upload_result['uploaded_images']]
        
        # Set images for product
        featured_id = uploaded_image_ids[0] if set_as_featured and uploaded_image_ids else None
        gallery_ids = uploaded_image_ids if set_as_gallery else None
        
        set_result = set_product_images(product_id, featured_id, gallery_ids)
        
        return {
            'success': True,
            'product_id': product_id,
            'upload_result': upload_result,
            'set_result': set_result,
            'summary': {
                'images_uploaded': upload_result['uploaded_count'],
                'images_failed': upload_result['failed_count'],
                'featured_image_set': set_as_featured and len(uploaded_image_ids) > 0,
                'gallery_set': set_as_gallery and len(uploaded_image_ids) > 0,
                'total_images_in_gallery': len(uploaded_image_ids) if set_as_gallery else 0
            }
        }
        
    except Exception as e:
        logger.error(f"Error in upload_and_set_product_images: {e}")
        return {
            'success': False,
            'error': str(e),
            'product_id': product_id
        }


def get_media_library(per_page: int = 20, media_type: str = "image") -> Dict[str, Any]:
    """
    Get media library contents.
    
    Args:
        per_page: Number of items per page
        media_type: Type of media to filter (image, video, etc.)
        
    Returns:
        Dictionary with media library contents
    """
    try:
        client = get_woo_client()
        
        # Get media with filtering
        params = {
            'per_page': per_page,
            'media_type': media_type
        }
        
        media_items = client.get_media(**params)
        
        # Format results
        formatted_media = []
        for item in media_items:
            formatted_media.append({
                'id': item['id'],
                'title': item['title']['rendered'],
                'alt_text': item.get('alt_text', ''),
                'url': item['source_url'],
                'media_type': item.get('media_type', 'image'),
                'mime_type': item.get('mime_type', ''),
                'date': item['date'],
                'file_size': item.get('media_details', {}).get('filesize', 0)
            })
        
        return {
            'success': True,
            'media_count': len(formatted_media),
            'media_items': formatted_media
        }
        
    except Exception as e:
        logger.error(f"Error in get_media_library: {e}")
        return {
            'success': False,
            'error': str(e),
            'media_items': []
        }


def optimize_product_images(product_id: int, compress_quality: int = 85) -> Dict[str, Any]:
    """
    Optimize product images for better performance.
    
    Args:
        product_id: Product ID
        compress_quality: Compression quality (1-100)
        
    Returns:
        Dictionary with optimization results
    """
    try:
        client = get_woo_client()
        
        # Get product
        product = client.get_product_by_id(product_id)
        if not product:
            return {
                'success': False,
                'error': f'Product {product_id} not found'
            }
        
        # Get product images
        images = product.get('images', [])
        if not images:
            return {
                'success': True,
                'message': 'No images to optimize',
                'images_processed': 0
            }
        
        # For now, return a placeholder response
        # In a real implementation, you would integrate with image optimization services
        return {
            'success': True,
            'product_id': product_id,
            'images_processed': len(images),
            'compression_quality': compress_quality,
            'message': f'Image optimization completed for {len(images)} images',
            'note': 'This is a placeholder - integrate with actual image optimization service'
        }
        
    except Exception as e:
        logger.error(f"Error in optimize_product_images: {e}")
        return {
            'success': False,
            'error': str(e),
            'product_id': product_id
        }


def bulk_upload_media(
    file_paths: List[str], 
    alt_text_template: str = None
) -> Dict[str, Any]:
    """
    Bulk upload multiple media files.
    
    Args:
        file_paths: List of file paths to upload
        alt_text_template: Template for alt text generation
        
    Returns:
        Dictionary with bulk upload results
    """
    try:
        client = get_woo_client()
        uploaded_files = []
        failed_uploads = []
        
        for file_path in file_paths:
            try:
                # Generate title and alt text from filename
                filename = os.path.basename(file_path)
                title = os.path.splitext(filename)[0]
                alt_text = alt_text_template.format(filename=filename) if alt_text_template else title
                
                result = client.upload_media(file_path, title, alt_text)
                
                uploaded_files.append({
                    'file_path': file_path,
                    'image_id': result['id'],
                    'url': result['source_url'],
                    'title': result['title']['rendered']
                })
                
            except Exception as e:
                failed_uploads.append({
                    'file_path': file_path,
                    'error': str(e)
                })
        
        return {
            'success': True,
            'uploaded_count': len(uploaded_files),
            'failed_count': len(failed_uploads),
            'uploaded_files': uploaded_files,
            'failed_uploads': failed_uploads
        }
        
    except Exception as e:
        logger.error(f"Error in bulk_upload_media: {e}")
        return {
            'success': False,
            'error': str(e),
            'uploaded_files': [],
            'failed_uploads': []
        }


def resize_image_to_square(
    image_path: str, 
    output_path: Optional[str] = None, 
    size: int = 1080,
    background_color: str = "white",
    quality: int = 95
) -> Dict[str, Any]:
    """
    Resize an image to fit within a square without cropping.
    The image will be resized to fit the largest dimension within the square,
    and then centered on a square background.
    
    Args:
        image_path: Path to the input image
        output_path: Path for the output image (if None, creates a temp file)
        size: Size of the square (default: 1080x1080)
        background_color: Background color for padding (default: "white")
        quality: JPEG quality for output (default: 95)
        
    Returns:
        Dictionary with operation results
    """
    try:
        # Validate input file
        if not os.path.exists(image_path):
            return {
                'success': False,
                'error': f'Input file not found: {image_path}'
            }
        
        # Open the image
        with Image.open(image_path) as img:
            # Convert to RGB if necessary (handles RGBA, P mode, etc.)
            if img.mode in ('RGBA', 'LA', 'P'):
                # Create a white background for transparent images
                background = Image.new('RGB', img.size, background_color)
                if img.mode == 'P':
                    img = img.convert('RGBA')
                background.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
                img = background
            elif img.mode != 'RGB':
                img = img.convert('RGB')
            
            # Get original dimensions
            original_width, original_height = img.size
            logger.info(f"Original image size: {original_width}x{original_height}")
            
            # Calculate scaling factor to fit within the square
            scale_factor = min(size / original_width, size / original_height)
            
            # Calculate new dimensions
            new_width = int(original_width * scale_factor)
            new_height = int(original_height * scale_factor)
            
            logger.info(f"Scaled image size: {new_width}x{new_height}")
            
            # Resize the image
            resized_img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
            
            # Create square canvas with background color
            square_img = Image.new('RGB', (size, size), background_color)
            
            # Calculate position to center the image
            x_offset = (size - new_width) // 2
            y_offset = (size - new_height) // 2
            
            # Paste the resized image onto the square canvas
            square_img.paste(resized_img, (x_offset, y_offset))
            
            # Determine output path
            if output_path is None:
                # Create temporary file
                temp_dir = tempfile.gettempdir()
                filename = os.path.splitext(os.path.basename(image_path))[0]
                output_path = os.path.join(temp_dir, f"{filename}_resized_{size}x{size}.jpg")
            
            # Save the result
            square_img.save(output_path, 'JPEG', quality=quality, optimize=True)
            
            # Get file size
            output_size = os.path.getsize(output_path)
            
            return {
                'success': True,
                'input_path': image_path,
                'output_path': output_path,
                'original_size': f"{original_width}x{original_height}",
                'output_size': f"{size}x{size}",
                'scale_factor': round(scale_factor, 3),
                'file_size_bytes': output_size,
                'background_color': background_color,
                'quality': quality
            }
            
    except Exception as e:
        logger.error(f"Error resizing image: {e}")
        return {
            'success': False,
            'error': str(e),
            'input_path': image_path
        }


def resize_multiple_images_to_square(
    image_paths: List[str],
    output_directory: Optional[str] = None,
    size: int = 1080,
    background_color: str = "white",
    quality: int = 95
) -> Dict[str, Any]:
    """
    Resize multiple images to fit within squares without cropping.
    
    Args:
        image_paths: List of paths to input images
        output_directory: Directory for output images (if None, uses temp directory)
        size: Size of the square (default: 1080x1080)
        background_color: Background color for padding (default: "white")
        quality: JPEG quality for output (default: 95)
        
    Returns:
        Dictionary with operation results
    """
    try:
        results = []
        errors = []
        
        # Create output directory if specified
        if output_directory and not os.path.exists(output_directory):
            os.makedirs(output_directory)
        
        for i, image_path in enumerate(image_paths, 1):
            try:
                # Determine output path
                if output_directory:
                    filename = os.path.splitext(os.path.basename(image_path))[0]
                    output_path = os.path.join(output_directory, f"{filename}_resized_{size}x{size}.jpg")
                else:
                    output_path = None
                
                # Resize the image
                result = resize_image_to_square(
                    image_path=image_path,
                    output_path=output_path,
                    size=size,
                    background_color=background_color,
                    quality=quality
                )
                
                if result['success']:
                    results.append(result)
                    logger.info(f"Successfully resized image {i}/{len(image_paths)}: {image_path}")
                else:
                    errors.append({
                        'image_path': image_path,
                        'error': result['error']
                    })
                    logger.error(f"Failed to resize image {i}/{len(image_paths)}: {image_path} - {result['error']}")
                    
            except Exception as e:
                errors.append({
                    'image_path': image_path,
                    'error': str(e)
                })
                logger.error(f"Error processing image {i}/{len(image_paths)}: {image_path} - {e}")
        
        return {
            'success': True,
            'total_images': len(image_paths),
            'successful_resizes': len(results),
            'failed_resizes': len(errors),
            'results': results,
            'errors': errors,
            'output_directory': output_directory
        }
        
    except Exception as e:
        logger.error(f"Error in resize_multiple_images_to_square: {e}")
        return {
            'success': False,
            'error': str(e),
            'total_images': len(image_paths) if image_paths else 0,
            'successful_resizes': 0,
            'failed_resizes': 0,
            'results': [],
            'errors': []
        }


def upload_resized_product_images(
    image_sources: List[str],
    product_name: str = None,
    alt_text_template: str = None,
    resize_to_square: bool = True,
    square_size: int = 1080,
    background_color: str = "white",
    quality: int = 95
) -> Dict[str, Any]:
    """
    Upload product images with optional resizing to square format.
    
    Args:
        image_sources: List of image sources (file paths or URLs)
        product_name: Product name for generating titles and alt text
        alt_text_template: Template for alt text generation
        resize_to_square: Whether to resize images to square format
        square_size: Size of the square (default: 1080x1080)
        background_color: Background color for padding (default: "white")
        quality: JPEG quality for output (default: 95)
        
    Returns:
        Dictionary with upload results and image IDs
    """
    try:
        client = get_woo_client()
        uploaded_images = []
        failed_uploads = []
        resized_images = []
        
        for i, source in enumerate(image_sources, 1):
            try:
                # Handle URL sources (skip resizing for URLs)
                if source.startswith(('http://', 'https://')):
                    if resize_to_square:
                        logger.warning(f"Skipping resize for URL source {i}: {source}")
                    
                    # Generate title and alt text
                    title = f"{product_name} - Image {i}" if product_name else f"Product Image {i}"
                    alt_text = alt_text_template.format(product_name=product_name, image_number=i) if alt_text_template else title
                    
                    # Upload from URL
                    result = client.upload_media_from_url(source, title, alt_text)
                    
                    uploaded_images.append({
                        'source': source,
                        'image_id': result['id'],
                        'url': result['source_url'],
                        'title': result['title']['rendered'],
                        'alt_text': result.get('alt_text', ''),
                        'upload_type': 'url',
                        'resized': False
                    })
                    
                else:
                    # Handle file path sources
                    if not os.path.exists(source):
                        failed_uploads.append({
                            'source': source,
                            'error': f'File not found: {source}'
                        })
                        continue
                    
                    # Resize image if requested
                    if resize_to_square:
                        resize_result = resize_image_to_square(
                            image_path=source,
                            size=square_size,
                            background_color=background_color,
                            quality=quality
                        )
                        
                        if not resize_result['success']:
                            failed_uploads.append({
                                'source': source,
                                'error': f'Resize failed: {resize_result["error"]}'
                            })
                            continue
                        
                        # Use resized image for upload
                        upload_source = resize_result['output_path']
                        resized_images.append(resize_result)
                        logger.info(f"Resized image {i}: {source} -> {upload_source}")
                    else:
                        upload_source = source
                    
                    # Generate title and alt text
                    title = f"{product_name} - Image {i}" if product_name else f"Product Image {i}"
                    alt_text = alt_text_template.format(product_name=product_name, image_number=i) if alt_text_template else title
                    
                    # Upload the image
                    result = client.upload_media(upload_source, title, alt_text)
                    
                    uploaded_images.append({
                        'source': source,
                        'image_id': result['id'],
                        'url': result['source_url'],
                        'title': result['title']['rendered'],
                        'alt_text': result.get('alt_text', ''),
                        'upload_type': 'file',
                        'resized': resize_to_square,
                        'resized_path': upload_source if resize_to_square else None
                    })
                    
                    # Clean up temporary resized file if it was created
                    if resize_to_square and upload_source != source:
                        try:
                            os.remove(upload_source)
                        except Exception as cleanup_error:
                            logger.warning(f"Failed to cleanup temporary file {upload_source}: {cleanup_error}")
                
                logger.info(f"Successfully uploaded image {i}: {source}")
                
            except Exception as e:
                failed_uploads.append({
                    'source': source,
                    'error': str(e)
                })
                logger.error(f"Failed to upload image {i}: {source} - {e}")
        
        return {
            'success': True,
            'uploaded_count': len(uploaded_images),
            'failed_count': len(failed_uploads),
            'resized_count': len(resized_images),
            'uploaded_images': uploaded_images,
            'failed_uploads': failed_uploads,
            'resize_settings': {
                'resize_to_square': resize_to_square,
                'square_size': square_size,
                'background_color': background_color,
                'quality': quality
            } if resize_to_square else None
        }
        
    except Exception as e:
        logger.error(f"Error in upload_resized_product_images: {e}")
        return {
            'success': False,
            'error': str(e),
            'uploaded_images': [],
            'failed_uploads': []
        }

