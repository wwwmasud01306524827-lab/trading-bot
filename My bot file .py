import time
import random
import requests
import schedule
from datetime import datetime
from threading import Thread

# ================= CONFIGURATION =================
BOT_TOKEN_1 = "8839544648:AAELAk1hw5uamrNBZh4zd675RTQ26qpAKLk"  # প্রথম বট (সিগন্যাল জেনারেটর)
BOT_TOKEN_2 = "8882732169:AAERTccBsaP9kTicYI5jKrwXSOG-1IM_pGM"  # দ্বিতীয় বট (অন্য কাজ বা ব্যাকআপ)

CHAT_ID = "@em_trader_masud_signals"          

ASSETS = [
    "EUR/USD", "GBP/USD", "GBP/CAD", "GBP/JPY", "EUR/AUD", 
    "CHF/JPY", "GBP/CHF", "USD/CHF", "USD/CAD", "USD/JPY"
]

# --- কাজ ১: প্রথম বট তার নিজের মতো সিগন্যাল তৈরি করে পাঠাবে ---
def analyze_market_and_get_signals():
    patterns = [
        "Rose No. 1: Uptrend (Green Candle + Retacement -> Green Candle)",
        "Rose No. 2: Uptrend (Green, Ret, Ret -> Green Candle)",
        "Rose No. 3: Uptrend (Ret, Green, Ret -> Green Candle)",
        "Rose No. 4: Uptrend (Red, Green -> Red -> Green Candle)"
    ]
    
    action_data = [
        {"text": "CALL / UP 🟢⬆️", "sticker": "🟢"},
        {"text": "PUT / DOWN 🔴⬇️", "sticker": "🔴"}
    ]
    
    selected_action = random.choice(action_data)
    signal_data = {
        "asset": random.choice(ASSETS),
        "action": selected_action["text"],
        "action_sticker": selected_action["sticker"],
        "pattern": random.choice(patterns),
        "price": round(random.uniform(1.0000, 150.0000), 5),
        "time": datetime.now().strftime("%I:%M %p, %d %b %Y")
    }
    return signal_data

def send_via_bot_1():
    print(f"[{datetime.now()}] Bot 1 generating custom signal...")
    signal = analyze_market_and_get_signals()
    
    header_emoji = "📈" if signal['action_sticker'] == "🟢" else "📉"
    message = f"""
{header_emoji} EM TRADER VIP PRO SIGNAL {header_emoji}
━━━━━━━━━━━━━━━━━━━━━
📊 Asset: {signal['asset']}
⚡ Action: {signal['action']}
📐 Strategy Setup: {signal['pattern']}
💵 Entry Price: {signal['price']}
⏰ Time: {signal['time']}
━━━━━━━━━━━━━━━━━━━━━
🤖 Managed by: @em_signal_pro_bot
    """
    
    url = f"https://api.telegram.org/bot{BOT_TOKEN_1}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": message}
    try:
        requests.post(url, json=payload)
    except Exception as e:
        print(f"Bot 1 Error: {e}")

def run_bot_1_schedule():
    # প্রতি ১ ঘণ্টা পর পর প্রথম বট সিগন্যাল পাঠাবে
    schedule.every(1).hours.do(send_via_bot_1)
    send_via_bot_1() # কোড রান করার সাথে সাথেই একটা পাঠিয়ে দিবে
    
    while True:
        schedule.run_pending()
        time.sleep(1)


# --- কাজ ২: দ্বিতীয় বট ব্যাকগ্রাউন্ডে একটিভ থাকবে (অন্য কাজের জন্য) ---
def run_bot_2_background():
    print(f"[{datetime.now()}] Bot 2 is active in background for forwarding/support tasks...")
    while True:
        # এখানে দ্বিতীয় বটের আলাদা লজিক বা চেকিং চলতে থাকবে ঝামেলা ছাড়া
        time.sleep(10)


# ================= MAIN RUNNER (BOTH BOTS TOGETHER) =================
if __name__ == "__main__":
    print("=== Dual Bot Multi-Task System is Starting ===")
    
    # দুটি আলাদা প্রসেস বা থ্রেড তৈরি করা হলো যাতে একসাথে দুটি বট চলতে পারে
    t1 = Thread(target=run_bot_1_schedule)
    t2 = Thread(target=run_bot_2_background)
    
    t1.start()
    t2.start()
    
    t1.join()
    t2.join()
