from pyrogram import Client, filters
import asyncio

# --- بيانات الحساب والبروكسي ---
API_ID = 21885297
API_HASH = "aff86ce694c2528e5f811939f6cfca80"
BOT_TOKEN = "8772605199:AAHLtN6FNs2QTh7sGD6dzaZiAtmryd-bacg"

# إعداد البوت مع البروكسي الإجباري لـ PythonAnywhere
app = Client(
    "sarwar_final_session",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN,
    proxy=dict(
        hostname="proxy.server",
        port=3128
    )
)

# --- أوامر البوت ---

@app.on_message(filters.command("start"))
async def start_command(client, message):
    user_name = message.from_user.first_name
    await message.reply_text(
        f" اهلاً بك يا عزيزي {user_name} في بوتك الجديد! 🚀\n\n"
        "أنا الآن أعمل مباشرة من السيرفر الخاص بك.\n"
        "أرسل لي أي شيء وسأرد عليك فوراً."
    )

@app.on_message(filters.text & ~filters.command("start"))
async def echo(client, message):
    await message.reply_text(f"لقد أرسلت: {message.text}\nأنا شغال يا بطل! ✅")

# تشغيل البوت
print("🚀 البوت بدأ العمل يا بطل... اذهب لتليجرام الآن!")
app.run()
