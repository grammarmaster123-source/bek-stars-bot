from fastapi import FastAPI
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
