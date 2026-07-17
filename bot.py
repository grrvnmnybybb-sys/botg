https://www.instagram.com/reel/Dam835bsg4E/?igsh=NzIxeGlzbWh3ZTcxfrom telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    ContextTypes,
    filters,
)
import random

TOKEN = "8654697187:AAGnBPGgxrp805gOeUgIA9kYFBNRr744DLc"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🧩 معما", callback_data="puzzle")],
        [InlineKeyboardButton("🎮 بازی", callback_data="game")]
    ]

    await update.message.reply_text(
        "سلام! کارت چیه؟",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "puzzle":
        context.user_data["mode"] = "puzzle"
        context.user_data["answer"] = "سایه"

        await query.message.reply_text(
            "🧩 معما:\nهمیشه همراه تو هستم، ولی در تاریکی ناپدید می‌شوم. من چی هستم؟"
        )

    elif query.data == "game":
        context.user_data["mode"] = "game"
        context.user_data["number"] = random.randint(1, 10)

        await query.message.reply_text(
            "🎮 بازی حدس عدد\nمن یک عدد بین 1 تا 10 انتخاب کرده‌ام. حدس بزن!"
        )

async def messages(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if context.user_data.get("mode") == "puzzle":
        if text.strip() == context.user_data["answer"]:
            await update.message.reply_text("✅ آفرین! جواب درست: سایه")
        else:
            await update.message.reply_text("❌ اشتباهه، دوباره تلاش کن.")

    elif context.user_data.get("mode") == "game":
        try:
            guess = int(text)
            number = context.user_data["number"]

            if guess == number:
                await update.message.reply_text("🎉 درست حدس زدی!")
            elif guess < number:
                await update.message.reply_text("⬆️ عدد بزرگ‌تره.")
            else:
                await update.message.reply_text("⬇️ عدد کوچک‌تره.")
        except:
            await update.message.reply_text("فقط یک عدد وارد کن.")

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(buttons))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, messages))

app.run_polling()

