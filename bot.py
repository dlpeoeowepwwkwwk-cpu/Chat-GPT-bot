from openai import OpenAI
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

TELEGRAM_TOKEN = "YAHAN_TELEGRAM_TOKEN"
OPENAI_KEY = "YAHAN_OPENAI_KEY"

client = OpenAI(api_key=OPENAI_KEY)

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    r = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": update.message.text}],
    )
    await update.message.reply_text(r.choices[0].message.content)

app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply))
app.run_polling()
