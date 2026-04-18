# 🤖 Telegram User Info Bot

Telegram foydalanuvchilari haqida batafsil ma'lumot olish va profil rasmlarini yuklab beruvchi bot.

---

## 🚀 Imkoniyatlari

✔ Foydalanuvchi ID sini aniqlash
✔ Username va to‘liq ismni chiqarish
✔ Bio (about) ma'lumotini olish
✔ Telefon raqamini aniqlash (agar mavjud bo‘lsa)
✔ Barcha profil rasmlarini yuklab berish

---

## 🧠 Qanday ishlaydi

1. Botga `/start` yuborasiz
2. Username yuborasiz (masalan: `@telegram`)
3. Bot quyidagilarni chiqaradi:

   * ID
   * Ism / Familiya
   * Bio
   * Telefon (agar mavjud bo‘lsa)
   * Profil rasmlari

---

## ⚙️ O‘rnatish (Setup)

### 1. Repository ni clone qilish

```bash
$ git clone https://github.com/uzhackuzb-wq/telegram-user-info-bot.git

$ cd telegram-user-info-bot
```

---

### 2. Virtual environment (venv) yaratish

```bash
$ python3 -m venv .venv

$ source .venv/bin/activate
```

---

### 3. Kutubxonalarni o‘rnatish (venv ichida)

```bash
$ pip install telethon python-dotenv
```

---

### 4. `.env` fayl yaratish

```env
API_ID=YOUR_API_ID
API_HASH=YOUR_API_HASH
BOT_TOKEN=YOUR_BOT_TOKEN
```

---

## ▶️ Ishga tushirish

```bash
$ python bot.py
```

---

## 📂 Loyihaning tuzilishi

```
telegram-user-info-bot/
│
├── bot.py
├── .env
├── .gitignore
├── profile_photos/
└── README.md
```

---

## 🔐 Xavfsizlik

⚠️ `.env` faylni GitHub’ga yuklamang
⚠️ API kalitlaringizni hech kim bilan ulashmang

---

## 🛠 Texnologiyalar

* Python 🐍
* Telethon (Telegram API)
* dotenv

---

## 📌 Eslatma

Bu loyiha faqat **ta'lim va o‘rganish maqsadida** yaratilgan.
Foydalanuvchi ma'lumotlaridan noto‘g‘ri foydalanish taqiqlanadi.

---

## 🛡️ Xavfsizlik siyosati

Colibri Academy va UzHack xavfsizlikni birinchi o‘ringa qo‘yadi. Ushbu vosita faqat  sizni bloklagan va szga notanish bulgan profil egalarini aniqlash  maqsadida yaratilgan. Uni boshqa maqsadlarda ishlatishdan saqlaning. 

---

## 👤 Muallif haqida

**khud0x** — UzHack kanali asoschisi va Colibri Academy platformasining yaratuvchisi va egasi.

---

## ⭐ Qo‘llab-quvvatlash

Agar loyiha yoqqan bo‘lsa — ⭐ bosishni unutmang!
