from fastapi import FastAPI

app = FastAPI()

orders = {
    "101": {"item": "Smart Watch", "amount": 6000, "status": "Shipped - Kal pahunch jayega"},
    "102": {"item": "Earbuds", "amount": 2500, "status": "Delivered"}
}

@app.get("/check-order")
def check_order(order_id: str):
    order = orders.get(order_id)
    if not order:
        return {"message": "Order ID nahi mila. Kripya sahi number dein."}
    
    discount = 500 if order["amount"] >= 5000 else 0
    return {
        "order_id": order_id,
        "item": order["item"],
        "status": order["status"],
        "special_discount": f"Rs. {discount} cashback eligible"
    }
  
