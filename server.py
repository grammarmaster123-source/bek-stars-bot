import os
import requests
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse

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
}

app = FastAPI()

# Paystars API orqali avtomatik buyurtma yuborish funksiyasi
def send_to_paystars(telegram_id, service_type, package_name):
    api_key = os.getenv("API_KEY")
    url = "https://paystars.uz/api/v1/order"
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    data = {
        "telegram_id": telegram_id,
        "type": service_type,       # "premium" yoki "stars"
        "package": package_name     
    }
    
    try:
        response = requests.post(url, json=data, headers=headers)
        return response.json()
    except Exception as e:
        print(f"Xatolik yuz berdi: {e}")
        return {"status": "error", "message": str(e)}

@app.get("/", response_class=HTMLResponse)
async def home():
    return """
    <!DOCTYPE html>
    <html lang="uz">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>PremiumStars Do'koni</title>
        <script src="https://telegram.org/js/telegram-web-app.js"></script>
        <style>
            body {
                background-color: #0f172a;
                color: #ffffff;
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
                padding: 20px;
                margin: 0;
            }
            h1 { text-align: center; font-size: 22px; margin-bottom: 5px; }
            .subtitle { text-align: center; color: #94a3b8; font-size: 13px; margin-bottom: 25px; }
            .section-title { font-size: 18px; margin: 20px 0 10px 5px; color: #38bdf8; }
            .grid {
                display: grid;
                grid-template-columns: 1fr 1fr;
                gap: 10px;
            }
            .card {
                background: #1e293b;
                border-radius: 14px;
                padding: 15px;
                text-align: center;
                box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            }
            .card h3 { margin: 0 0 5px 0; font-size: 16px; }
            .card p { color: #34d399; font-size: 14px; font-weight: bold; margin: 0 0 12px 0; }
            .btn {
                background: #2563eb;
                color: white;
                border: none;
                padding: 8px 12px;
                border-radius: 10px;
                font-size: 13px;
                font-weight: bold;
                width: 100%;
                cursor: pointer;
            }
            .btn:active { background: #1d4ed8; }
        </style>
    </head>
    <body>
        <h1>⭐ PremiumStars Do'koni</h1>
        <div class="subtitle">O‘zbekistondagi eng qulay narxlar!</div>
        
        <div class="section-title">✨ Telegram Premium</div>
        <div class="grid">
            <div class="card">
                <h3>1 oy</h3>
                <p>45 000 so'm</p>
                <button class="btn" onclick="buy('premium', '1_month')">Sotib olish</button>
            </div>
            <div class="card">
                <h3>3 oy</h3>
                <p>176 000 so'm</p>
                <button class="btn" onclick="buy('premium', '3_months')">Sotib olish</button>
            </div>
            <div class="card">
                <h3>6 oy</h3>
                <p>228 000 so'm</p>
                <button class="btn" onclick="buy('premium', '6_months')">Sotib olish</button>
            </div>
            <div class="card">
                <h3>12 oy</h3>
                <p>387 000 so'm</p>
                <button class="btn" onclick="buy('premium', '12_months')">Sotib olish</button>
            </div>
        </div>

        <div class="section-title">🌟 Telegram Stars</div>
        <div class="grid">
            <div class="card">
                <h3>100 Stars</h3>
                <p>26 500 so'm</p>
                <button class="btn" onclick="buy('stars', 100)">Sotib olish</button>
            </div>
            <div class="card">
                <h3>150 Stars</h3>
                <p>40 000 so'm</p>
                <button class="btn" onclick="buy('stars', 150)">Sotib olish</button>
            </div>
            <div class="card">
                <h3>250 Stars</h3>
                <p>63 000 so'm</p>
                <button class="btn" onclick="buy('stars', 250)">Sotib olish</button>
            </div>
            <div class="card">
                <h3>350 Stars</h3>
                <p>87 000 so'm</p>
                <button class="btn" onclick="buy('stars', 350)">Sotib olish</button>
            </div>
            <div class="card">
                <h3>500 Stars</h3>
                <p>121 000 so'm</p>
                <button class="btn" onclick="buy('stars', 500)">Sotib olish</button>
            </div>
            <div class="card">
                <h3>750 Stars</h3>
                <p>180 000 so'm</p>
                <button class="btn" onclick="buy('stars', 750)">Sotib olish</button>
            </div>
            <div class="card">
                <h3>1000 Stars</h3>
                <p>236 500 so'm</p>
                <button class="btn" onclick="buy('stars', 1000)">Sotib olish</button>
            </div>
            <div class="card">
                <h3>1500 Stars</h3>
                <p>352 000 so'm</p>
                <button class="btn" onclick="buy('stars', 1500)">Sotib olish</button>
            </div>
        </div>

        <script>
            let tg = window.Telegram.WebApp;
            tg.expand();

            function buy(type, pkg) {
                let userId = tg.initDataUnsafe?.user?.id;
                if (!userId) {
                    alert("Iltimos, botni Telegram orqali oching!");
                    return;
                }
                
                if(confirm("Tanlangan xizmatni sotib olishni tasdiqlaysizmi?")) {
                    fetch('/api/order', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({ telegram_id: userId, type: type, package: pkg })
                    })
                    .then(res => res.json())
                    .then(data => {
                        alert("Buyurtma qabul qilindi! Tez orada taqdim etiladi.");
                    })
                    .catch(err => {
                        alert("Xatolik yuz berdi. Iltimos @bekha_271 ga yozing.");
                    });
                }
            }
        </script>
    </body>
    </html>
    """

@app.post("/api/order")
async def create_order(request: Request):
    data = await request.json()
    telegram_id = data.get("telegram_id")
    service_type = data.get("type")
    package = data.get("package")
    
    # Paystars API ga buyurtma yuborishni shu yerda chaqiramiz
    result = send_to_paystars(telegram_id, service_type, package)
    return JSONResponse(content={"status": "success", "result": result})
