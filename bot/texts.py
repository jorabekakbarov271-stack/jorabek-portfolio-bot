"""
Botning barcha matnlari shu yerda saqlanadi.
MarkdownV2 formatida yozilgan - maxsus belgilar (. ! - ( ) va h.k.) escape qilingan.
Dinamik qiymatlar (config'dan) escape_md() orqali xavfsiz kiritiladi.
"""

import re
from config import (
    OWNER_USERNAME,
    OWNER_PHONE,
    OWNER_EMAIL,
    INSTAGRAM_URL,
    LINKEDIN_URL,
    GITHUB_URL,
    TELEGRAM_CHANNEL_URL,
)


def escape_md(text: str) -> str:
    """MarkdownV2 uchun maxsus belgilarni escape qiladi (URL va matnlarda ishlatiladi)."""
    escape_chars = r"_*[]()~`>#+-=|{}.!"
    return re.sub(f"([{re.escape(escape_chars)}])", r"\\\1", text)


# ==================== BOSH SAHIFA ====================
WELCOME_TEXT = (
    "👋 *Assalomu alaykum\\!*\n\n"
    "Men — *Jo'rabek Akbarov*, professional dasturchi 💻\n"
    "Zamonaviy, tez va foydalanuvchiga qulay raqamli yechimlar yarataman — "
    "mobil ilovalardan sun'iy intellekt tizimlarigacha\\.\n\n"
    "🎯 *Asosiy yo'nalishlarim:*\n"
    "Android • Flutter • Telegram botlar • Python • Veb\\-dasturlash • "
    "AI • Firebase • SQLite • REST API\n\n"
    "📋 *Botda nimalarni topasiz:*\n"
    "👤 Men haqimda\n"
    "🎓 Ta'lim\n"
    "💻 Texnik ko'nikmalar\n"
    "🚀 Portfolio loyihalar\n"
    "🏆 Sertifikatlar\n"
    "📄 CV yuklab olish\n"
    "📷 Galereya\n"
    "📞 Aloqa ma'lumotlari\n"
    "💬 To'g'ridan\\-to'g'ri xabar\n"
    "🌐 Ijtimoiy tarmoqlar\n\n"
    "📌 *Men bilan nimalar bo'yicha bog'lanishingiz mumkin:*\n"
    "Android/Flutter loyihalar, Telegram bot yaratish, Python avtomatizatsiya, "
    "veb\\-sayt ishlab chiqish, AI loyihalar, biznes dasturlari, talabalik "
    "loyihalari, texnik konsultatsiya, frilans ishlar, hamkorlik va "
    "IT\\-yordam bo'yicha\\.\n\n"
    "👇 Quyidagi menyudan kerakli bo'limni tanlang va portfolio bilan tanishing\\."
)

# ==================== MEN HAQIMDA ====================
ABOUT_TEXT = (
    "👤 *Men haqimda*\n\n"
    "Salom\\! Men Jo'rabek Akbarov — dasturiy ta'minot yaratuvchi dasturchiman\\.\n\n"
    "Mening ishim — muammolarni real, ishlaydigan va chiroyli yechimlarga "
    "aylantirish\\. Kod yozishni nafaqat kasb, balki ijodiy jarayon sifatida "
    "ko'raman\\.\n\n"
    "🎯 *Mening missiyam:*\n"
    "Foydali, zamonaviy, tez va foydalanuvchiga qulay dasturiy ta'minot "
    "yaratish orqali real muammolarni hal qilish\\.\n\n"
    "💡 *Qiziqishlarim:*\n"
    "• AI asosidagi ilovalar\n"
    "• Avtomatizatsiya tizimlari\n"
    "• Mobil texnologiyalar\n"
    "• Zamonaviy UI/UX dizayn\n"
    "• Raqamli yechimlar\n\n"
    "Har bir loyihaga mas'uliyat va diqqat bilan yondashaman\\."
)

# ==================== TA'LIM ====================
EDUCATION_TEXT = (
    "🎓 *Ta'lim*\n\n"
    "🏫 *Qarshi Davlat Texnika Universiteti*\n"
    "Sun'iy Intellekt fakulteti\n"
    "_Talaba_\n\n"
    "📚 *Yo'nalish:*\n"
    "Dasturiy injiniring va sun'iy intellekt texnologiyalari bo'yicha "
    "chuqurlashtirilgan ta'lim\\.\n\n"
    "🎯 *Diplom ishi:*\n"
    "Korxona ombori va inventarizatsiya boshqaruvi uchun axborot tizimi\\.\n\n"
    "📖 O'quv jarayonida nazariy bilim bilan bir qatorda amaliy loyihalar "
    "ustida faol ishlab kelaman\\."
)

# ==================== TEXNIK KO'NIKMALAR ====================
SKILLS_TEXT = (
    "💻 *Texnik ko'nikmalar*\n\n"
    "📱 *Mobil dasturlash:*\n"
    "• Flutter\n"
    "• Android \\(native asoslari\\)\n\n"
    "🐍 *Backend va dasturlash tillari:*\n"
    "• Python \\(asosiy til\\)\n"
    "• Telegram Bot API\n"
    "• REST API integratsiyasi\n\n"
    "🌐 *Veb\\-dasturlash:*\n"
    "• Flask\n"
    "• HTML / CSS / JavaScript\n\n"
    "🗄 *Ma'lumotlar bazasi:*\n"
    "• SQLite\n"
    "• PostgreSQL\n"
    "• Firebase\n\n"
    "🤖 *Sun'iy intellekt:*\n"
    "• AI\\-powered ilovalar\n"
    "• Avtomatizatsiya tizimlari\n\n"
    "🛠 *Boshqa vositalar:*\n"
    "• Git / GitHub\n"
    "• Render\\.com \\(deploy\\)\n"
    "• Clean Architecture, Provider \\(Flutter\\)"
)

# ==================== PORTFOLIO ====================
PORTFOLIO_TEXT = (
    "🚀 *Portfolio loyihalar*\n\n"
    "Quyida so'nggi loyihalarimdan ba'zilari keltirilgan\\.\n\n"
    "1️⃣ *Telegram Quiz Bot*\n"
    "Python \\+ SQLite asosida yaratilgan, variantli test tizimi, "
    "guruh chatlarda ishlashga moslashtirilgan\\.\n\n"
    "2️⃣ *Ombor va Inventarizatsiya Axborot Tizimi*\n"
    "Diplom loyihasi — korxona ombori boshqaruvi uchun to'liq axborot "
    "tizimi\\.\n\n"
    "3️⃣ *AgroServis*\n"
    "Flask \\+ SQLite asosidagi qishloq xo'jaligi xizmatlari platformasi, "
    "rol asosidagi kirish nazorati va bildirishnoma tizimi bilan\\.\n\n"
    "4️⃣ *Hemis Test \\(Flutter\\)*\n"
    "Clean Architecture, Provider va SQFlite asosida qurilgan test "
    "ilovasi, ikki xil test rejimi bilan\\.\n\n"
    "5️⃣ *So'z Bog'lash*\n"
    "HTML/JavaScript asosidagi o'zbekcha so'z o'yini\\.\n\n"
    "_Loyihalar haqida batafsil ma'lumot va manba kodlar uchun murojaat "
    "qiling\\._"
)

# ==================== SERTIFIKATLAR ====================
CERTIFICATES_TEXT = (
    "🏆 *Sertifikatlar*\n\n"
    "Bu bo'limda mening malaka va yutuqlarimni tasdiqlovchi "
    "sertifikatlar joylashtirilgan\\.\n\n"
    "_Sertifikatlar tez orada shu yerga qo'shiladi\\._"
)
CERTIFICATES_EMPTY_TEXT = (
    "📭 Hozircha sertifikatlar yuklanmagan\\.\n"
    "Tez orada bu bo'lim to'ldiriladi\\."
)

# ==================== CV ====================
CV_CAPTION = (
    "📄 *Jo'rabek Akbarov — CV*\n\n"
    "To'liq rezyumeni yuklab oling va tajriba, ko'nikma hamda "
    "loyihalarim bilan batafsil tanishing\\."
)
CV_NOT_FOUND_TEXT = (
    "⚠️ Hozircha CV fayli yuklanmagan\\.\n"
    "Iltimos, keyinroq qayta urinib ko'ring yoki bevosita murojaat qiling\\."
)

# ==================== GALEREYA ====================
GALLERY_TEXT = (
    "📷 *Galereya*\n\n"
    "Loyihalardan skrinshotlar, taqdimotlar va boshqa vizual materiallar "
    "shu yerda joylashadi\\.\n\n"
    "_Galereya tez orada to'ldiriladi\\._"
)
GALLERY_EMPTY_TEXT = (
    "📭 Hozircha galereya bo'sh\\.\n"
    "Tez orada rasmlar qo'shiladi\\."
)

# ==================== ALOQA ====================
CONTACT_TEXT = (
    "📞 *Aloqa ma'lumotlari*\n\n"
    f"👤 Username: @{escape_md(OWNER_USERNAME)}\n"
    f"📱 Telefon: {escape_md(OWNER_PHONE)}\n"
    f"✉️ Email: {escape_md(OWNER_EMAIL)}\n\n"
    "📌 *Qanday masalalar bo'yicha murojaat qilishingiz mumkin:*\n"
    "• Android/Flutter ilova ishlab chiqish\n"
    "• Telegram bot yaratish\n"
    "• Python avtomatizatsiya\n"
    "• Veb\\-sayt ishlab chiqish\n"
    "• AI loyihalar\n"
    "• Biznes dasturlari\n"
    "• Talabalik loyihalari\n"
    "• Texnik konsultatsiya\n"
    "• Frilans ishlar\n"
    "• Hamkorlik va sheriklik\n"
    "• IT\\-yordam va texnik qo'llab\\-quvvatlash\n\n"
    "💬 Pastdagi tugma orqali to'g'ridan\\-to'g'ri murojaat qiling\\!"
)

# ==================== IJTIMOIY TARMOQLAR ====================
SOCIAL_TEXT = (
    "🌐 *Ijtimoiy tarmoqlar*\n\n"
    "Loyihalarim va faoliyatim haqida ko'proq bilish uchun quyidagi "
    "tarmoqlarga tashrif buyuring\\:"
)

# ==================== UMUMIY ====================
BACK_TO_MENU_TEXT = "🏠 Bosh menyuga qaytish uchun pastdagi tugmani bosing\\."
