from woocommerce import API
from pathlib import Path
import json
import logging
from typing import Dict, List, Optional, Any
logger = logging.getLogger(__name__)

class WooClient:
    def __init__(self, config_path: str = "./config.json"):
        if not Path(config_path).is_absolute():
            current_dir = Path(__file__).parent
            config_path = current_dir.parent / config_path

        self.config = self._load_config(str(config_path))
        self.api = self._create_api_client()

    def _load_config(self, config_path: str) -> Dict[str, str]:
        """Load WooCommerce configuration from JSON file."""
        try:
            config_file = Path(config_path)
            if not config_file.exists():
                raise FileNotFoundError(f"Configuration file not found: {config_path}")

            with open(config_file, 'r') as f:
                config = json.load(f)

            required_keys = ['store_url', 'consumer_key', 'consumer_secret', 'api_version']
            missing_keys = [key for key in required_keys if key not in config]

            if missing_keys:
                raise ValueError(f"Missing required configuration keys: {missing_keys}")
            
            # WordPress credentials are optional but recommended for media uploads
            wp_credentials = ['wp_username', 'wp_password', 'wp_application_password']
            missing_wp = [key for key in wp_credentials if key not in config]
            if missing_wp:
                logger.warning(f"WordPress credentials missing: {missing_wp}. Media uploads may not work.")

            return config

        except Exception as e:
            logger.error(f"Failed to load configuration: {e}")
            raise

    def _create_api_client(self) -> API:
        """Create WooCommerce API client."""
        try:
            return API(
                url=self.config['store_url'],
                consumer_key=self.config['consumer_key'],
                consumer_secret=self.config['consumer_secret'],
                version=self.config['api_version'],
                timeout=30
            )

        except Exception as e:
            logger.error(f"Failed to create WooCommerce API client: {e}")
            raise

    def get_products(self, **params) -> List[Dict[str, Any]]:
        try:
            response = self.api.get("products", params=params)
            if response.status_code == 200:
                return response.json()
            else:
                raise Exception(f"API request failed: {response.status_code} - {response.text}")
        except Exception as e:
            logger.error(f"Failed to fetch products: {e}")
            raise

    def get_product_by_id(self, product_id: int) -> Optional[Dict[str, Any]]:
        try:
            response = self.api.get(f"products/{product_id}")
            if response.status_code == 200:
                return response.json()
            else:
                raise Exception(f"API request failed: {response.status_code} - {response.text}")
        except Exception as e:
            logger.error(f"Failed to fetch product by ID: {e}")
            raise

    def update_product(self, product_id: int, data: Dict[str, Any]):
        try:
            response = self.api.put(f"products/{product_id}", data)
            if response.status_code == 200:
                return response.json()
            else:
                raise Exception(f"API request failed: {response.status_code} - {response.text}")
        except Exception as e:
            logger.error(f"Failed to update product {product_id}: {e}")
            raise

    def get_categories(self, **params) -> List[Dict[str, Any]]:
        """Fetch product categories."""
        try:
            response = self.api.get("products/categories", params=params)
            if response.status_code == 200:
                return response.json()
            else:
                raise Exception(f"API request failed: {response.status_code} - {response.text}")
        except Exception as e:
            logger.error(f"Failed to fetch categories: {e}")
            raise

    def create_category(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new product category."""
        try:
            response = self.api.post("products/categories", data)
            if response.status_code == 201:
                return response.json()
            else:
                raise Exception(f"API request failed: {response.status_code} - {response.text}")
        except Exception as e:
            logger.error(f"Failed to create category: {e}")
            raise

    def update_category(self, category_id: int, data: Dict[str, Any]) -> Dict[str, Any]:
        """Update an existing product category."""
        try:
            response = self.api.put(f"products/categories/{category_id}", data)
            if response.status_code == 200:
                return response.json()
            else:
                raise Exception(f"API request failed: {response.status_code} - {response.text}")
        except Exception as e:
            logger.error(f"Failed to update category {category_id}: {e}")
            raise

    def delete_category(self, category_id: int) -> bool:
        """Delete a product category."""
        try:
            response = self.api.delete(f"products/categories/{category_id}", params={"force": True})
            if response.status_code == 200:
                return True
            else:
                raise Exception(f"API request failed: {response.status_code} - {response.text}")
        except Exception as e:
            logger.error(f"Failed to delete category {category_id}: {e}")
            raise

    def delete_product(self, product_id: int, force: bool = False) -> bool:
        """Delete a product."""
        try:
            response = self.api.delete(f"products/{product_id}", params={"force": force})
            if response.status_code == 200:
                return True
            else:
                raise Exception(f"API request failed: {response.status_code} - {response.text}")
        except Exception as e:
            logger.error(f"Failed to delete product {product_id}: {e}")
            raise

    def create_product(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new product."""
        try:
            response = self.api.post("products", data)
            if response.status_code == 201:
                return response.json()
            else:
                raise Exception(f"API request failed: {response.status_code} - {response.text}")
        except Exception as e:
            logger.error(f"Failed to create product: {e}")
            raise

    def upload_media(self, file_path: str, title: str = None, alt_text: str = None) -> Dict[str, Any]:
        """Upload media file to WordPress media library."""
        try:
            import os
            import mimetypes
            
            if not os.path.exists(file_path):
                raise Exception(f"File not found: {file_path}")
            
            # Get file info
            filename = os.path.basename(file_path)
            mime_type, _ = mimetypes.guess_type(file_path)
            
            # Prepare multipart form data
            with open(file_path, 'rb') as file:
                files = {
                    'file': (filename, file, mime_type)
                }
                
                data = {}
                if title:
                    data['title'] = title
                if alt_text:
                    data['alt_text'] = alt_text
                
                # Use requests directly for file upload
                import requests
                import base64
                
                # Try WordPress Application Password first, then username/password, then WooCommerce credentials
                headers = {
                    'Content-Disposition': f'attachment; filename="{filename}"'
                }
                
                # Method 1: WordPress Application Password (recommended)
                if self.config.get('wp_application_password'):
                    wp_username = self.config.get('wp_username', '')
                    app_password = self.config['wp_application_password']
                    credentials = f"{wp_username}:{app_password}"
                    encoded_credentials = base64.b64encode(credentials.encode()).decode()
                    headers['Authorization'] = f'Basic {encoded_credentials}'
                    logger.info("Using WordPress Application Password for authentication")
                
                # Method 2: WordPress Username/Password
                elif self.config.get('wp_username') and self.config.get('wp_password'):
                    wp_username = self.config['wp_username']
                    wp_password = self.config['wp_password']
                    credentials = f"{wp_username}:{wp_password}"
                    encoded_credentials = base64.b64encode(credentials.encode()).decode()
                    headers['Authorization'] = f'Basic {encoded_credentials}'
                    logger.info("Using WordPress Username/Password for authentication")
                
                # Method 3: Fallback to WooCommerce credentials (may not work)
                else:
                    credentials = f"{self.config['consumer_key']}:{self.config['consumer_secret']}"
                    encoded_credentials = base64.b64encode(credentials.encode()).decode()
                    headers['Authorization'] = f'Basic {encoded_credentials}'
                    logger.warning("Using WooCommerce credentials for WordPress API (may not work)")
                
                url = f"{self.config['store_url']}/wp-json/wp/v2/media"
                
                response = requests.post(url, files=files, data=data, headers=headers)
                
                if response.status_code == 201:
                    return response.json()
                else:
                    raise Exception(f"Upload failed: {response.status_code} - {response.text}")
                    
        except Exception as e:
            logger.error(f"Failed to upload media: {e}")
            raise

    def upload_media_from_url(self, image_url: str, title: str = None, alt_text: str = None) -> Dict[str, Any]:
        """Upload media from URL to WordPress media library."""
        try:
            import requests
            import tempfile
            import os
            from urllib.parse import urlparse
            
            # Download image from URL
            response = requests.get(image_url)
            if response.status_code != 200:
                raise Exception(f"Failed to download image from URL: {response.status_code}")
            
            # Get filename from URL
            parsed_url = urlparse(image_url)
            filename = os.path.basename(parsed_url.path)
            if not filename or '.' not in filename:
                filename = f"image_{hash(image_url)}.jpg"
            
            # Create temporary file
            with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(filename)[1]) as temp_file:
                temp_file.write(response.content)
                temp_file_path = temp_file.name
            
            try:
                # Upload the temporary file
                result = self.upload_media(temp_file_path, title, alt_text)
                return result
            finally:
                # Clean up temporary file
                os.unlink(temp_file_path)
                
        except Exception as e:
            logger.error(f"Failed to upload media from URL: {e}")
            raise

    def get_media(self, **params) -> List[Dict[str, Any]]:
        """Get media files from WordPress media library."""
        try:
            response = self.api.get("media", params=params)
            if response.status_code == 200:
                return response.json()
            else:
                raise Exception(f"API request failed: {response.status_code} - {response.text}")
        except Exception as e:
            logger.error(f"Failed to fetch media: {e}")
            raise

    def get_orders(self, **params) -> List[Dict[str, Any]]:
        """Get orders from WooCommerce."""
        try:
            response = self.api.get("orders", params=params)
            if response.status_code == 200:
                return response.json()
            else:
                raise Exception(f"API request failed: {response.status_code} - {response.text}")
        except Exception as e:
            logger.error(f"Failed to fetch orders: {e}")
            raise

    def set_product_image(self, product_id: int, image_id: int) -> Dict[str, Any]:
        """Set featured image for a product."""
        try:
            product_data = {
                'featured_media': image_id
            }
            response = self.api.put(f"products/{product_id}", product_data)
            if response.status_code == 200:
                return response.json()
            else:
                raise Exception(f"API request failed: {response.status_code} - {response.text}")
        except Exception as e:
            logger.error(f"Failed to set product image: {e}")
            raise

    def set_product_gallery(self, product_id: int, image_ids: List[int]) -> Dict[str, Any]:
        """Set product gallery images."""
        try:
            product_data = {
                'images': [{'id': img_id} for img_id in image_ids]
            }
            response = self.api.put(f"products/{product_id}", product_data)
            if response.status_code == 200:
                return response.json()
            else:
                raise Exception(f"API request failed: {response.status_code} - {response.text}")
        except Exception as e:
            logger.error(f"Failed to set product gallery: {e}")
            raise

    def add_image_to_gallery(self, product_id: int, image_id: int) -> Dict[str, Any]:
        """Add an image to existing product gallery."""
        try:
            # Get current product
            product = self.get_product_by_id(product_id)
            if not product:
                raise Exception(f"Product {product_id} not found")
            
            # Get current images
            current_images = product.get('images', [])
            current_image_ids = [img.get('id') for img in current_images if img.get('id')]
            
            # Add new image if not already present
            if image_id not in current_image_ids:
                current_image_ids.append(image_id)
                return self.set_product_gallery(product_id, current_image_ids)
            else:
                return {"message": f"Image {image_id} already in gallery"}
                
        except Exception as e:
            logger.error(f"Failed to add image to gallery: {e}")
            raise

    def remove_image_from_gallery(self, product_id: int, image_id: int) -> Dict[str, Any]:
        """Remove an image from product gallery."""
        try:
            # Get current product
            product = self.get_product_by_id(product_id)
            if not product:
                raise Exception(f"Product {product_id} not found")
            
            # Get current images
            current_images = product.get('images', [])
            current_image_ids = [img.get('id') for img in current_images if img.get('id')]
            
            # Remove image if present
            if image_id in current_image_ids:
                current_image_ids.remove(image_id)
                return self.set_product_gallery(product_id, current_image_ids)
            else:
                return {"message": f"Image {image_id} not found in gallery"}
                
        except Exception as e:
            logger.error(f"Failed to remove image from gallery: {e}")
            raise

    def get_store_info(self) -> Dict[str, Any]:
        """Get basic store information."""
        try:
            # Get system status for store info
            response = self.api.get("system_status")
            if response.status_code == 200:
                return response.json()
            else:
                raise Exception(f"API request failed: {response.status_code} - {response.text}")
        except Exception as e:
            logger.error(f"Failed to fetch store info: {e}")
            raise

    # ============================================================================
    # PRODUCT VARIATION METHODS
    # ============================================================================

    def get_variations(self, product_id: int, **params) -> List[Dict[str, Any]]:
        """Get all variations for a specific product."""
        try:
            response = self.api.get(f"products/{product_id}/variations", params=params)
            if response.status_code == 200:
                return response.json()
            else:
                raise Exception(f"API request failed: {response.status_code} - {response.text}")
        except Exception as e:
            logger.error(f"Failed to fetch variations for product {product_id}: {e}")
            raise

    def get_variation_by_id(self, product_id: int, variation_id: int) -> Optional[Dict[str, Any]]:
        """Get a specific variation by ID."""
        try:
            response = self.api.get(f"products/{product_id}/variations/{variation_id}")
            if response.status_code == 200:
                return response.json()
            else:
                raise Exception(f"API request failed: {response.status_code} - {response.text}")
        except Exception as e:
            logger.error(f"Failed to fetch variation {variation_id} for product {product_id}: {e}")
            raise

    def create_variation(self, product_id: int, data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new variation for a product."""
        try:
            response = self.api.post(f"products/{product_id}/variations", data)
            if response.status_code == 201:
                return response.json()
            else:
                raise Exception(f"API request failed: {response.status_code} - {response.text}")
        except Exception as e:
            logger.error(f"Failed to create variation for product {product_id}: {e}")
            raise

    def update_variation(self, product_id: int, variation_id: int, data: Dict[str, Any]) -> Dict[str, Any]:
        """Update an existing variation."""
        try:
            response = self.api.put(f"products/{product_id}/variations/{variation_id}", data)
            if response.status_code == 200:
                return response.json()
            else:
                raise Exception(f"API request failed: {response.status_code} - {response.text}")
        except Exception as e:
            logger.error(f"Failed to update variation {variation_id} for product {product_id}: {e}")
            raise

    def delete_variation(self, product_id: int, variation_id: int) -> bool:
        """Delete a variation."""
        try:
            response = self.api.delete(f"products/{product_id}/variations/{variation_id}")
            if response.status_code == 200:
                return True
            else:
                raise Exception(f"API request failed: {response.status_code} - {response.text}")
        except Exception as e:
            logger.error(f"Failed to delete variation {variation_id} for product {product_id}: {e}")
            raise

    def get_product_attributes(self, product_id: int) -> List[Dict[str, Any]]:
        """Get attributes for a product (useful for creating variations)."""
        try:
            product = self.get_product_by_id(product_id)
            if not product:
                raise Exception(f"Product {product_id} not found")
            
            return product.get('attributes', [])
        except Exception as e:
            logger.error(f"Failed to fetch attributes for product {product_id}: {e}")
            raise

    # ============================================================================
    # ORDER MANAGEMENT METHODS
    # ============================================================================

    def get_order(self, order_id: int) -> Optional[Dict[str, Any]]:
        """Get a specific order by ID."""
        try:
            response = self.api.get(f"orders/{order_id}")
            if response.status_code == 200:
                return response.json()
            else:
                raise Exception(f"API request failed: {response.status_code} - {response.text}")
        except Exception as e:
            logger.error(f"Failed to fetch order {order_id}: {e}")
            raise

    def create_order(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new order."""
        try:
            response = self.api.post("orders", data)
            if response.status_code == 201:
                return response.json()
            else:
                raise Exception(f"API request failed: {response.status_code} - {response.text}")
        except Exception as e:
            logger.error(f"Failed to create order: {e}")
            raise

    def update_order(self, order_id: int, data: Dict[str, Any]) -> Dict[str, Any]:
        """Update an existing order."""
        try:
            response = self.api.put(f"orders/{order_id}", data)
            if response.status_code == 200:
                return response.json()
            else:
                raise Exception(f"API request failed: {response.status_code} - {response.text}")
        except Exception as e:
            logger.error(f"Failed to update order {order_id}: {e}")
            raise

    def delete_order(self, order_id: int) -> bool:
        """Delete an order."""
        try:
            response = self.api.delete(f"orders/{order_id}")
            if response.status_code == 200:
                return True
            else:
                raise Exception(f"API request failed: {response.status_code} - {response.text}")
        except Exception as e:
            logger.error(f"Failed to delete order {order_id}: {e}")
            raise

    # ============================================================================
    # CUSTOMER MANAGEMENT METHODS
    # ============================================================================

    def get_customers(self, **params) -> List[Dict[str, Any]]:
        """Get customers from WooCommerce."""
        try:
            response = self.api.get("customers", params=params)
            if response.status_code == 200:
                return response.json()
            else:
                raise Exception(f"API request failed: {response.status_code} - {response.text}")
        except Exception as e:
            logger.error(f"Failed to fetch customers: {e}")
            raise

    def get_customer(self, customer_id: int) -> Optional[Dict[str, Any]]:
        """Get a specific customer by ID."""
        try:
            response = self.api.get(f"customers/{customer_id}")
            if response.status_code == 200:
                return response.json()
            else:
                raise Exception(f"API request failed: {response.status_code} - {response.text}")
        except Exception as e:
            logger.error(f"Failed to fetch customer {customer_id}: {e}")
            raise

    def create_customer(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new customer."""
        try:
            response = self.api.post("customers", data)
            if response.status_code == 201:
                return response.json()
            else:
                raise Exception(f"API request failed: {response.status_code} - {response.text}")
        except Exception as e:
            logger.error(f"Failed to create customer: {e}")
            raise

    def update_customer(self, customer_id: int, data: Dict[str, Any]) -> Dict[str, Any]:
        """Update an existing customer."""
        try:
            response = self.api.put(f"customers/{customer_id}", data)
            if response.status_code == 200:
                return response.json()
            else:
                raise Exception(f"API request failed: {response.status_code} - {response.text}")
        except Exception as e:
            logger.error(f"Failed to update customer {customer_id}: {e}")
            raise