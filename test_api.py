import requests, os, json
API_URL = os.getenv("API_URL", "https://YOUR_RENDER_URL/create-order")
order_data = {
    "product_id": "your_product_id",
    "amount": 1000,
    "currency": "NGN",
    "customer": {
        "email": "customer@example.com",
        "name": "John Doe",
        "phone": "08012345678"
    },
    "redirect_url": "https://yourdomain.com/payment-success"
}
resp = requests.post(API_URL, json=order_data)
print("Status:", resp.status_code)
try:
    print("JSON:", json.dumps(resp.json(), indent=2))
except Exception:
    print("Response text:", resp.text)
