# Jo'rabek Akbarov — Portfolio Telegram Bot

Professional portfolio Telegram bot: Jo'rabek Akbarov haqida ma'lumot, ta'lim,
ko'nikmalar, portfolio loyihalar, sertifikatlar, CV, galereya va aloqa
ma'lumotlarini o'zida jamlagan bot.

## 📁 Loyiha strukturasi

```
telegram_portfolio_bot/
├── main.py                  # Botni ishga tushiruvchi asosiy fayl
├── config.py                 # Muhit o'zgaruvchilari va sozlamalar
├── requirements.txt           # Python kutubxonalari
├── .env.example               # Muhit o'zgaruvchilari namunasi
├── bot/
│   ├── texts.py                # Barcha matnlar (MarkdownV2)
│   ├── keyboards.py            # Inline tugmalar (menyular)
│   └── handlers/
│       ├── start.py             # /start va bosh menyu
│       ├── about.py             # Men haqimda
│       ├── education.py         # Ta'lim
│       ├── skills.py            # Texnik ko'nikmalar
│       ├── portfolio.py         # Portfolio loyihalar
│       ├── certificates.py      # Sertifikatlar (rasm bilan)
│       ├── cv.py                # CV yuklab olish (fayl bilan)
│       ├── gallery.py           # Galereya (rasm bilan)
│       ├── contact.py           # Aloqa ma'lumotlari
│       └── social.py            # Ijtimoiy tarmoqlar
└── data/
    ├── cv/                     # CV fayli shu yerga joylashtiriladi (PDF)
    ├── gallery/                # Galereya rasmlari (JPG/PNG)
    └── certificates/           # Sertifikat rasmlari (JPG/PNG)
```

## ⚙️ O'rnatish

1. **Kutubxonalarni o'rnatish:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Muhit o'zgaruvchilarini sozlash:**
   ```bash
   cp .env.example .env
   ```
   `.env` faylini oching va quyidagilarni to'ldiring:
   - `BOT_TOKEN` — @BotFather orqali olingan bot tokeni
   - `OWNER_USERNAME`, `OWNER_PHONE`, `OWNER_EMAIL` — aloqa ma'lumotlaringiz
   - `INSTAGRAM_URL`, `LINKEDIN_URL`, `GITHUB_URL`, `TELEGRAM_CHANNEL_URL` — ijtimoiy tarmoq havolalari

3. **CV faylini joylashtirish:**
   `Jorabek_Akbarov_CV.pdf` faylini `data/cv/` papkasiga joylashtiring
   (yoki `config.py` dagi `CV_FILE_PATH` ni o'zgartiring).

4. **Galereya va sertifikat rasmlarini joylashtirish:**
   Mos JPG/PNG fayllarni `data/gallery/` va `data/certificates/`
   papkalariga qo'shing — bot ularni avtomatik topib, media guruh
   sifatida yuboradi.

5. **Botni ishga tushirish:**
   ```bash
   python main.py
   ```

## ✏️ Matnlarni tahrirlash

Barcha matnlar `bot/texts.py` faylida joylashgan. MarkdownV2 formatida
yozilgan, shuning uchun maxsus belgilarni (`. ! - ( ) # +` va h.k.)
o'zgartirsangiz, ular oldida `\\` belgisini qo'yishni unutmang, yoki
`escape_md()` funksiyasidan foydalaning.

## ➕ Yangi bo'lim qo'shish

1. `bot/texts.py` ga yangi matn qo'shing.
2. `bot/keyboards.py` da tegishli tugmani qo'shing (`callback_data` bilan).
3. `bot/handlers/` ichida yangi fayl yarating (masalan `reviews.py`),
   boshqa handlerlar namunasida `*_callback` funksiyasi va
   `register_*_handlers` funksiyasini yozing.
4. `bot/handlers/__init__.py` da import qiling va
   `register_all_handlers` ichiga qo'shing.

## 🚀 Deploy

Bot Render\.com, Railway, VPS yoki boshqa istalgan Python muhitida
`python main.py` orqali ishga tushiriladi. Uzluksiz ishlashi uchun
`systemd`, `supervisor` yoki platformaning worker/background service
xizmatidan foydalanish tavsiya etiladi.
