import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
import requests
import os

BOT_TOKEN = os.getenv('BOT_TOKEN')  # Render’dan token çekecek

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Merhaba! BSC yeni pair’ler için /newpairs yaz.")

async def new_pairs(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = "https://api.dexscreener.com/latest/dex/pairs/bsc"
    params = {'sort': 'pairAge', 'order': 'asc', 'limit': 5}
    response = requests.get(url, params=params)
    if response.status_code == 200:
        data = response.json()['pairs']
        pairs = [f"{pair['baseToken']['symbol']}/{pair['quoteToken']['symbol']} - Volume: ${pair['volume']['h24']:,} - Likidite: ${pair['liquidity']['usd']:,}\nLink: https://dexscreener.com/bsc/{pair['pairAddress']}" for pair in data if float(pair['liquidity']['usd']) > 50000]
        message = "🆕 BSC Yeni Pairs:\n\n" + "\n".join(pairs) if pairs else "Yeni pair bulunamadı."
        await update.message.reply_text(message)
    else:
        await update.message.reply_text("Hata: Veri alınamadı.")

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("newpairs", new_pairs))
    app.run_polling()

if __name__ == '__main__':
    main()
