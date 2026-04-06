from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# এখানে তোমার নতুন token বসাবে
Your token was replaced with a new one. You can use this token to access HTTP API:
"8617200080:AAFm_g6uKidya0qSBkYt83MnhVZp5952Q68"

# start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hello! আমি MCQ Bot 🤖\nএকটা প্রশ্ন পাঠাও।")

# MCQ logic (simple demo)
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()

    if "2+2" in text:
        await update.message.reply_text("Answer: 4 ✅")
    elif "capital of bangladesh" in text:
        await update.message.reply_text("Dhaka 🇧🇩")
    else:
        await update.message.reply_text("আমি শুধু MCQ চিনতে পারি 😅")

# main function
def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()