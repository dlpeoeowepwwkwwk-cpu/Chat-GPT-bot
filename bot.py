from openai import OpenAI
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

TELEGRAM_TOKEN = "9014772615:AAGYQKzmyfX8StUKMuzHkfuxOrX_fhMRBxM"
OPENAI_KEY = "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"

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
