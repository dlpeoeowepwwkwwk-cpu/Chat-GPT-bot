import os
import logging
from collections import defaultdict, deque

from openai import AsyncOpenAI
from telegram import Update
from telegram.constants import ChatAction
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

BOT_TOKEN = os.getenv("BOT_TOKEN", "9014772615:AAGYQKzmyfX8StUKMuzHkfuxOrX_fhMRBxM")
OPENAI_KEY = os.getenv("OPENAI_API_KEY", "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")
MODEL = os.getenv("OPENAI_MODEL", "gpt-5")  # latest model ka naam yahan change karo

SYSTEM_PROMPT = (
    "Tum ek helpful assistant ho. User ki language me jawab do (Hindi/Hinglish/English)."
)
MAX_HISTORY = 20

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

client = AsyncOpenAI(api_key=OPENAI_KEY)
history = defaultdict(lambda: deque(maxlen=MAX_HISTORY))


async def start(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Namaste! 👋 Main ChatGPT bot hu. Kuch bhi poocho.\n"
        "/reset - chat history clear karo"
    )


async def reset(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    history.pop(update.effective_user.id, None)
    await update.message.reply_text("✅ History clear ho gayi.")


async def chat(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    text = update.message.text
    history[uid].append({"role": "user", "content": text})
    await ctx.bot.send_chat_action(update.effective_chat.id, ChatAction.TYPING)

    try:
        resp = await client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "system", "content": SYSTEM_PROMPT}, *history[uid]],
        )
        reply = resp.choices[0].message.content or "..."
        history[uid].append({"role": "assistant", "content": reply})
    except Exception as e:
        logging.exception("OpenAI error")
        reply = f"❌ Error: {e}"

    for i in range(0, len(reply), 4000):  # Telegram limit 4096
        await update.message.reply_text(reply[i:i + 4000])


def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("reset", reset))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, chat))
    app.run_polling()


if __name__ == "__main__":
    main()
