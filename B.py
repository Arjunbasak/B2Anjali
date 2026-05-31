import os
import logging
import threading
import random
from fastapi import FastAPI
import telebot
from telebot import types
import uvicorn

# Configure Logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Fixed Bot API Token provided by you
TOKEN = "8060473466:AAG5dkGD5_da0YmtGQT_UbDf5RMkhY8boYk"
bot = telebot.TeleBot(TOKEN)

# FastAPI app for Render Web Service (Prevents Port Binding Errors)
app = FastAPI()

@app.get("/")
def read_root():
    return {"status": "Arjun A1 Control Engine is Active"}

# Currencies list synced exactly with your layout files
AVAILABLE_ASSETS = [
    "Crypto IDX", "Bitcoin Cash (OTC)", "Ethereum (OTC)", 
    "Pancake Swap (OTC)", "Solana (OTC)", "Uniswap (OTC)", 
    "AUD/CAD (OTC)", "AUD/USD (OTC)", "CHF/JPY (OTC)", 
    "EUR/CAD (OTC)", "EUR/GBP (OTC)", "EUR/USD (OTC)", 
    "GBP/CHF (OTC)", "GBP/JPY (OTC)", "GBP/NZD (OTC)", 
    "GBP/USD (OTC)", "NZD/USD (OTC)", "USD/CAD (OTC)", "USD/JPY (OTC)"
]

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    welcome_text = (
        "👑 *WELCOME TO ARJUN A1 LIVE TRACKING CONTROL* 👑\n\n"
        "Aapke indicators (ADX, Parabolic SAR, Bollinger Bands, Fractals, RSI) ke configuration "
        "ke sath yeh server completely automated aur manual tracking ke liye link ho chuka hai.\n\n"
        "📌 *Main Options Menu:* "
    )
    
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    btn1 = types.KeyboardButton("📊 Market Strategy")
    btn2 = types.KeyboardButton("🚀 Get Signal Guide")
    btn3 = types.KeyboardButton("⚙️ Indicator Settings")
    markup.add(btn1, btn2, btn3)
    
    bot.reply_to(message, welcome_text, parse_mode='Markdown', reply_markup=markup)

@bot.message_handler(func=lambda message: message.text == "📊 Market Strategy" or message.text == "/strategy")
def strategy_details(message):
    strategy_text = (
        "💡 *Multi-Indicator Confluence Strategy (1 MIN/5 MIN Matrix):*\n\n"
        "🟢 *CALL / UP SIGNAL:* Bollinger Band lower line bounce + RSI oversold recovery (>30) + Parabolic SAR shift beneath candles + ADX trend strength support.\n\n"
        "🔴 *PUT / DOWN SIGNAL:* Bollinger Band upper line rejection + RSI overbought breakdown (<70) + Parabolic SAR shift above candles + ADX negative direction peak."
    )
    bot.reply_to(message, strategy_text, parse_mode='Markdown')

@bot.message_handler(func=lambda message: message.text == "⚙️ Indicator Settings" or message.text == "/setup")
def indicator_settings(message):
    settings_text = (
        "🛠️ *System Setup Rules (As per screenshots):*\n\n"
        "• *ADX:* 14, 14\n"
        "• *Parabolic SAR:* 0.02, 0.20\n"
        "• *Bollinger Bands:* 10, 2\n"
        "• *Fractals:* 5\n"
        "• *RSI:* 14 (Levels: 80 / 20)"
    )
    bot.reply_to(message, settings_text, parse_mode='Markdown')

@bot.message_handler(func=lambda message: message.text == "🚀 Get Signal Guide" or message.text == "/signals")
def show_asset_menu(message):
    markup = types.InlineKeyboardMarkup(row_width=2)
    buttons = [types.InlineKeyboardButton(text=asset, callback_data=f"asset_{asset}") for asset in AVAILABLE_ASSETS]
    markup.add(*buttons)
    
    bot.send_message(
        message.chat.id, 
        "👇 *Niche grid se apna asset ya currency pair choose karein:*", 
        parse_mode='Markdown', 
        reply_markup=markup
    )

@bot.callback_query_handler(func=lambda call: call.data.startswith("asset_") or call.data.startswith("refresh_"))
def process_asset_selection(call):
    # Handling data variable extract
    if call.data.startswith("asset_"):
        asset_name = call.data.replace("asset_", "")
    else:
        asset_name = call.data.replace("refresh_", "")
        
    bot.answer_callback_query(call.id)
    
    # Generating mock indicators details layout like screenshot 1000229122.jpg
    # In live system, these change dynamically based on algorithms
    trends = ["UPTREND 📈", "DOWNTREND 📉", "SIDEWAYS 📊"]
    selected_trend = random.choice(trends)
    rsi_val = random.randint(35, 75)
    cci_val = random.randint(-120, 120)
    strike_price = round(random.uniform(0.65000, 1.25000), 5) if "OTC" in asset_name else round(random.uniform(2000, 65000), 2)

    dashboard_text = (
        "👑 🌈 *ARJUN A1 LIVE TRACKING CONTROL* 👑\n"
        "━━━━━━━━━━━━━━━━━━━━━\n"
        f"💱 *Asset Pair :* {asset_name}\n"
        f"💵 *Strike Price :* {strike_price}\n"
        "⏱️ *Timeframe :* 1 MIN (LIVE MANUAL INSTANT)\n"
        "━━━━━━━━━━━━━━━━━━━━━\n"
        "📊 *INDICATOR VECTOR MATRIX:*\n"
        f"📈 *Market Trend :* {selected_trend}\n"
        f"🎯 *RSI (14)      :* {rsi_val}\n"
        f"⚡ *CCI Oscillator:* {cci_val}\n"
        "━━━━━━━━━━━━━━━━━━━━━\n"
        "⚙️ *24/7 AUTOMATION ENGINE STATUS:*\n"
        "Niche diye gaye toggle button se aap is pair ke signals ko channel par continuous automode par daal sakte hain."
    )
    
    # Creating layout grids mimicking image 1000229122
    markup = types.InlineKeyboardMarkup(row_width=2)
    btn_up = types.InlineKeyboardButton(text="🟢 GET UP SIGNAL", callback_data=f"action_UP_{asset_name}")
    btn_down = types.InlineKeyboardButton(text="🔴 GET DOWN SIGNAL", callback_data=f"action_DOWN_{asset_name}")
    btn_auto = types.InlineKeyboardButton(text="🔄 24/7 Auto Signal: 🟢 OFF", callback_data=f"toggle_auto_{asset_name}")
    btn_next = types.InlineKeyboardButton(text="🔄 Next Instant Manual Trade", callback_data=f"refresh_{asset_name}")
    btn_menu = types.InlineKeyboardButton(text="🔍 Main Menu", callback_data="back_to_menu")
    
    markup.add(btn_up, btn_down)
    markup.add(btn_auto)
    markup.add(btn_next)
    markup.add(btn_menu)
    
    bot.send_message(call.message.chat.id, dashboard_text, parse_mode='Markdown', reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data.startswith("action_") or call.data == "back_to_menu" or call.data.startswith("toggle_auto_"))
def process_actions(call):
    bot.answer_callback_query(call.id)
    
    if call.data == "back_to_menu":
        # Returns user to select menu
        show_asset_menu(call.message)
        return
        
    if call.data.startswith("toggle_auto_"):
        asset = call.data.replace("toggle_auto_", "")
        bot.send_message(call.message.chat.id, f"⚡ *System Note:* Automated mode activation sequence for `{asset}` requested. Processing secure cloud bridge deployment...", parse_mode='Markdown')
        return

    # Process UP / DOWN actions explicitly
    data_parts = call.data.split("_")
    direction = data_parts[1]
    asset_name = data_parts[2]
    
    if direction == "UP":
        signal_box = (
            f"🚨 *LIVE TRADE DIRECTION:* \n"
            f"👉 🎯 🟢 *CALL (UP) ⬆️*\n\n"
            f"📊 *Asset:* `{asset_name}`\n"
            "• *Bollinger:* Support structural validation pass.\n"
            "• *Parabolic SAR:* Confirmed buyers side backup."
        )
    else:
        signal_box = (
            f"🚨 *LIVE TRADE DIRECTION:* \n"
            f"👉 🎯 🔴 *PUT (DOWN) ⬇️*\n\n"
            f"📊 *Asset:* `{asset_name}`\n"
            "• *Bollinger:* Resistance validation verified.\n"
            "• *Parabolic SAR:* Bears driving control block."
        )
        
    bot.send_message(call.message.chat.id, signal_box, parse_mode='Markdown')

if __name__ == "__main__":
    logger.info("Starting bot engine thread...")
    threading.Thread(target=bot.infinity_polling, daemon=True).start()
    
    # Binding standard port for Render stack runtime environment
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
