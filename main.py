import os
import urllib.request
import json
from fastapi import FastAPI

app = FastAPI()

SUPABASE_URL = "https:/toaasvzizalqcsyylimf.supabase.co"
SUPABASE_KEY = os.environ.get("SUPABASE_KEY", "")

@app.get("/check-order")
def check_order(order_id: int):
    url = f"{SUPABASE_URL}/rest/v1/orders?order_id=eq.{order_id}&select=*"
    req = urllib.request.Request(url)
    req.add_header("apikey", SUPABASE_KEY)
    req.add_header("Authorization", f"Bearer {SUPABASE_KEY}")
    
    try:
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read().decode())
            if not data:
                return {"status": "Not Found", "message": f"Order ID {order_id} database mein nahi mila."}
            
            order = data[0]
            qty = order.get("quantity", 1)
            offer = "₹500 Cashback Eligible!" if qty >= 2 else "No Cashback (Buy 2+ items for ₹500 cashback)"
            
            return {
                "order_id": order.get("order_id"),
                "customer_name": order.get("customer_name"),
                "item": order.get("item_name"),
                "quantity": qty,
                "status": order.get("status"),
                "special_offer": offer
            }
    except Exception as e:
        return {"error": str(e)}
