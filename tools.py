import os
from typing import Any, Dict, Optional
import requests
from dotenv import load_dotenv

load_dotenv()

BACKEND_URL = os.getenv("BACKEND_URL", "http://127.0.0.1:8000").rstrip("/")


def _request(
    method: str,
    path: str,
    params: Optional[Dict[str, Any]] = None,
    json_data: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """Send an HTTP request to the FastAPI backend safely and return JSON or error details."""
    url = f"{BACKEND_URL}{path}"
    try:
        response = requests.request(method=method, url=url, params=params, json=json_data, timeout=15)
        try:
            data = response.json()
        except ValueError:
            data = {"raw_text": response.text}

        if response.status_code >= 400:
            return {
                "ok": False,
                "status_code": response.status_code,
                "error": data if isinstance(data, dict) else {"detail": data},
            }

        return {
            "ok": True,
            "status_code": response.status_code,
            "data": data,
        }
    except requests.RequestException as exc:
        return {
            "ok": False,
            "error": f"Backend connection error: {exc}",
        }


def list_categories() -> Dict[str, Any]:
    """List all current store categories/departments available to the customer."""
    return _request("GET", "/categories/")


def search_products(
    keyword: Optional[str] = None,
    category_id: Optional[int] = None,
    in_stock_only: bool = False,
) -> Dict[str, Any]:
    """Search products by name or keyword, optionally filter by category_id, and optionally filter only in-stock items."""
    params: Dict[str, Any] = {}
    if keyword:
        params["keyword"] = keyword
    if category_id is not None:
        params["category_id"] = category_id
    if in_stock_only:
        params["in_stock_only"] = True
    return _request("GET", "/products/", params=params)


def get_product_details(product_id: int) -> Dict[str, Any]:
    """Get full specifications, price, and remaining stock quantity for a single product by product_id."""
    return _request("GET", f"/products/{product_id}/")


def get_customer_cart(customer_name: str) -> Dict[str, Any]:
    """View items currently in a customer's shopping cart and the financial total using customer_name (WhatsApp ID)."""
    return _request("GET", f"/cart/{customer_name}/")


def add_item_to_cart(customer_name: str, product_id: int, quantity: int = 1) -> Dict[str, Any]:
    """Add a quantity of a product to the customer's cart after checking product availability."""
    payload = {
        "customer_name": customer_name,
        "product_id": product_id,
        "quantity": quantity,
    }
    return _request("POST", "/cart/items/", json_data=payload)


def remove_cart_item(item_id: int) -> Dict[str, Any]:
    """Remove a specific line item from the shopping cart by its cart item_id."""
    return _request("DELETE", f"/cart/items/{item_id}/")


def clear_customer_cart(customer_name: str) -> Dict[str, Any]:
    """Clear all items from a customer's shopping cart so they can start fresh."""
    return _request("DELETE", f"/cart/{customer_name}/")


def checkout_cart(customer_name: str, shipping_address: str) -> Dict[str, Any]:
    """Finalize purchase for a customer's cart, deduct real stock, and generate an order ID with shipping_address."""
    payload = {
        "customer_name": customer_name,
        "shipping_address": shipping_address,
    }
    return _request("POST", "/orders/checkout/", json_data=payload)


def track_order(order_id: int) -> Dict[str, Any]:
    """Check the current status and shipment details of an order by order_id."""
    return _request("GET", f"/orders/{order_id}/")


def cancel_order(order_id: int) -> Dict[str, Any]:
    """Cancel an active order by order_id and automatically restore reserved quantities back to stock."""
    return _request("PUT", f"/orders/{order_id}/cancel/")


ALL_TOOLS = [
    list_categories,
    search_products,
    get_product_details,
    get_customer_cart,
    add_item_to_cart,
    remove_cart_item,
    clear_customer_cart,
    checkout_cart,
    track_order,
    cancel_order,
]