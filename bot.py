import os

from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

from config import TOKEN
from pdf_reader import extract_text
from summarizer import summarize


# پیام شروع
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "سلام 👋\n\n"
        "به ربات Summify خوش اومدی.\n\n"
        "📚 فایل PDF کتابت را ارسال کن تا آن را برایت خلاصه کنم."
    )


# دریافت فایل PDF
async def receive_pdf(update: Update, context: ContextTypes.DEFAULT_TYPE):

    document = update.message.document

    if document is None:
        return

    if document.mime_type != "application/pdf":
        await update.message.reply_text(
            "❌ لطفاً فقط فایل PDF ارسال کنید."
        )
        return

    # ساخت پوشه books
    os.makedirs("books", exist_ok=True)

    # دانلود فایل
    telegram_file = await document.get_file()

    file_path = os.path.join("books", document.file_name)

    await telegram_file.download_to_drive(file_path)

    await update.message.reply_text("📖 در حال خواندن کتاب...")

    try:
        text = extract_text(file_path)

        await update.message.reply_text("🧠 در حال خلاصه‌سازی...")

        summary = summarize(text)

        # تلگرام حداکثر 4096 کاراکتر می‌پذیرد
        if len(summary) > 4000:
            summary = summary[:4000]

        await update.message.reply_text(summary)

    except Exception as e:
        await update.message.reply_text(
            f"❌ خطا در پردازش فایل\n\n{e}"
        )


# دستور راهنما
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "راهنما:\n\n"
        "1️⃣ فایل PDF کتاب را ارسال کنید.\n"
        "2️⃣ کمی صبر کنید.\n"
        "3️⃣ خلاصه کتاب را دریافت کنید."
    )


# اجرای ربات
def main():

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))

    app.add_handler(
        MessageHandler(
            filters.Document.PDF,
            receive_pdf,
        )
    )

    print("✅ Bot is running...")

    app.run_polling()


if __name__ == "__main__":
    main()