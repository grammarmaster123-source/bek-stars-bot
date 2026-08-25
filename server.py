# Telegram Premium narxlari (so'mda)
PREMIUM_PRICES = {
    "1_month": 45000,
    "3_months": 176000,
    "6_months": 228000,
    "12_months": 387000
}

# Telegram Stars narxlari (so'mda)
STARS_PRICES = {
    100: 26500,
    150: 40000,
    250: 63000,
    350: 87000,
    500: 121000,
    750: 180000,
    1000: 236500,
    1500: 352000
}from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
async def home():
    return """
    <!DOCTYPE html>
    <html lang="uz">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>PremiumStars Store</title>
        <script src="https://telegram.org/js/telegram-web-app.js"></script>
        <style>
            body {
                background-color: #0f172a;
                color: #ffffff;
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
                text-align: center;
                padding: 30px;
                margin: 0;
            }
            h1 { font-size: 24px; margin-bottom: 10px; }
            p { color: #94a3b8; font-size: 14px; margin-bottom: 30px; }
            .card {
                background: #1e293b;
                border-radius: 16px;
                padding: 20px;
                margin-bottom: 15px;
                box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            }
            .btn {
                background: #2563eb;
                color: white;
                border: none;
                padding: 12px 20px;
                border-radius: 12px;
                font-size: 16px;
                font-weight: bold;
                width: 100%;
                cursor: pointer;
                margin-top: 10px;
            }
        </style>
    </head>
    <body>
        <h1>⭐ PremiumStars Do'koni</h1>
        <p>Telegram Stars, Premium va Xizmatlar</p>
        
        <div class="card">
            <h3>Telegram Stars</h3>
            <p>Arzon narxlarda tezkor yetkazish</p>
            <button class="btn" onclick="alert('Tez orada ishga tushadi!')">Sotib olish</button>
        </div>

        <div class="card">
            <h3>Telegram Premium</h3>
            <p>1 oylik va 1 yillik obunalar</p>
            <button class="btn" onclick="alert('Tez orada ishga tushadi!')">Sotib olish</button>
        </div>
    </body>
    </html>
    """
import os
import requests

# Paystars API orqali avtomatik buyurtma yuborish funksiyasi
def send_to_paystars(telegram_id, service_type, package_name):
    api_key = os.getenv("API_KEY") # Render'ga kiritgan API kalitingizni o'zi oladi
    url = "https://paystars.uz/api/v1/order" # Paystars API manzili (agar o'zgacha bo'lsa to'g'rilaymiz)
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    data = {
        "telegram_id": telegram_id,
        "type": service_type,       # "premium" yoki "stars"
        "package": package_name     # masalan: "1_month" yoki 100
    }
    
    try:
        response = requests.post(url, json=data, headers=headers)
        return response.json()
    except Exception as e:
        print(f"Xatolik yuz berdi: {e}")
        return {"status": "error", "message": str(e)}
