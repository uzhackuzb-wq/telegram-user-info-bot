import os
import logging
from telethon import TelegramClient, events, Button
from telethon.errors import UsernameNotOccupiedError, UsernameInvalidError
from dotenv import load_dotenv

# 🔧 .env fayldan ma'lumotlarni yuklash
load_dotenv()
API_ID = uzingiznikini kiriting
API_HASH = 'uzingiznikini kiriting'
BOT_TOKEN = "shaxiy botingiznikini kiriting"

logging.basicConfig(level=logging.INFO)
log = logging.getLogger(__name__)

# 🤖 Bot client yaratamiz
bot = TelegramClient("user_info_bot", API_ID, API_HASH).start(bot_token=BOT_TOKEN)

# 📂 Profil rasmlari uchun papka
PROFILE_PHOTOS_DIR = "profile_photos"
os.makedirs(PROFILE_PHOTOS_DIR, exist_ok=True)

# 🏁 /start komandasi
@bot.on(events.NewMessage(pattern=r"^/start"))
async def start_handler(event):
    text = (
        "👋 Salom! Men foydalanuvchi haqida ma'lumot va profil rasmlarini topuvchi botman.\n\n"
        "🔹 Menga shunchaki username yuboring (masalan: `@telegram`)\n"
        "Men sizga foydalanuvchi **ID**, **ism**, **raqam (agar mavjud bo‘lsa)**, **bio** va **barcha profil rasmlarini** yuboraman."
    )
    await event.respond(text)

# 🔍 Username qabul qilish
@bot.on(events.NewMessage(incoming=True))
async def username_lookup(event):
    text = event.raw_text.strip()
    if not text.startswith("@"):
        return await event.reply("❗ Iltimos, username ni `@` belgisi bilan yuboring.\nMasalan: `@telegram`")

    username = text.lstrip("@")

    try:
        user = await bot.get_entity(username)
    except UsernameNotOccupiedError:
        return await event.reply("🚫 Bunday foydalanuvchi topilmadi.")
    except UsernameInvalidError:
        return await event.reply("❗ Noto‘g‘ri username format.")
    except Exception as e:
        log.exception("get_entity xatosi:")
        return await event.reply(f"⚠️ Xatolik: {e}")

    # 🧾 Ma’lumotlarni chiqarish
    info_lines = [
        f"👤 **Foydalanuvchi haqida ma'lumot:**",
        f"🆔 ID: `{getattr(user, 'id', 'Noma’lum')}`",
        f"🔗 Username: @{getattr(user, 'username', 'Yo‘q')}",
        f"📛 Ism: {getattr(user, 'first_name', 'Yo‘q')}",
        f"🧩 Familiya: {getattr(user, 'last_name', 'Yo‘q')}",
    ]

    # 🧠 Bio olish
    try:
        full = await bot(GetFullUserRequest(user.id))
        bio = getattr(full.about, "about", "Yo‘q")
        if bio:
            info_lines.append(f"📝 Bio: {bio}")
    except Exception:
        pass

    # 🔒 Telefon raqamini olish (agar sizda kontakt bo‘lsa)
    try:
        phone = getattr(user, "phone", None)
        if phone:
            info_lines.append(f"📞 Telefon: +{phone}")
    except Exception:
        info_lines.append("📞 Telefon: ❌ Mavjud emas")

    msg = "\n".join(info_lines)
    await event.reply(msg)

    # 🖼 Profil rasmlarini yuklab olish
    await event.respond("📸 Profil rasmlari yuklanmoqda, kuting...")

    photos = await bot.get_profile_photos(user)
    if not photos:
        return await event.respond("❌ Profil rasmlari topilmadi.")

    for i, photo in enumerate(photos, start=1):
        file_path = os.path.join(PROFILE_PHOTOS_DIR, f"{username}_{i}.jpg")
        await bot.download_media(photo, file=file_path)
        await event.respond(f"🖼 Rasm {i}:", file=file_path)

    await event.respond("✅ Barcha rasmlar yuborildi!")

# 🚀 Ishga tushirish
print("✅ Bot ishga tushdi. Telegramda /start yuboring.")
bot.run_until_disconnected()

