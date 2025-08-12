from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

media_storage = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Send me videos/photos and I’ll number them! Use /get <number> to download.")

async def save_media(update: Update, context: ContextTypes.DEFAULT_TYPE):
    file_id = None
    if update.message.photo:
        file_id = update.message.photo[-1].file_id
    elif update.message.video:
        file_id = update.message.video.file_id

    if file_id:
        number = len(media_storage) + 1
        media_storage[number] = file_id
        await update.message.reply_text(f"Saved as #{number}")

async def get_media(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Usage: /get <number>")
        return

    try:
        number = int(context.args[0])
        if number in media_storage:
            file_id = media_storage[number]
            if update.message:
                if file_id.startswith("BA"):
                    await update.message.reply_video(file_id)
                else:
                    await update.message.reply_photo(file_id)
        else:
            await update.message.reply_text("No media with that number.")
    except ValueError:
        await update.message.reply_text("Please enter a valid number.")

if __name__ == "__main__":
    app = ApplicationBuilder().token("8071721037:AAFXV59Rca-UEmJSNC_pREBcqm53E1Z-DxY").build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("get", get_media))
    app.add_handler(MessageHandler(filters.PHOTO | filters.VIDEO, save_media))

    app.run_polling()