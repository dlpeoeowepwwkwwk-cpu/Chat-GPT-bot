import logging
from openai import AsyncOpenAI
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes,
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

# ====== YAHAN APNI DETAILS DAALEIN (quotes ke andar) ======
TELEGRAM_TOKEN = "9014772615:AAGYQKzmyfX8StUKMuzHkfuxOrX_fhMRBxM"
OPENAI_API_KEY = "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"
MODEL = "gpt-4o-mini"
# ==========================================================

client = AsyncOpenAI(api_key=OPENAI_API_KEY)

SYSTEM_PROMPT = "You are a helpful assistant. Reply in the same language as the user."
MAX_HISTORY = 10  # kitne purane messages yaad rakhne hain


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["history"] = []
    await update.message.reply_text("Namaste! Mujhse kuch bhi poochhiye.")


async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    history = context.user_data.setdefault("history", [])
    history.append({"role": "user", "content": update.message.text})
    history[:] = history[-MAX_HISTORY:]

    try:
        r = await client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "system", "content": SYSTEM_PROMPT}] + history,
        )
        answer = r.choices[0].message.content
        history.append({"role": "assistant", "content": answer})
        await update.message.reply_text(answer)
    except Exception:
        logger.exception("OpenAI error")
        await update.message.reply_text("Abhi error aaya, thodi der baad try karein.")


def main():
    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply))
    logger.info("Bot chal gaya...")
    app.run_polling()
    if __name__ == "__main__":
    main()
    
