import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import Command
from datetime import datetime, timedelta

# 🔑 Настройки
API_TOKEN = "8444733065:AAGYZ1lcJH7xofN9PGWQsk4bgtfTYPbgJFY"
ADMIN_ID = 930701700
CHANNEL_ID = "@erkaboyeva_kreditlar"  # твой канал

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# Данные о доступе
user_access = {}

# 🏠 START
@dp.message(Command("start"))
async def start(message: types.Message):
    markup = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📘 Kurs sotib olish", callback_data="buy_course")]
    ])
    await message.answer(
        "👋 Assalomu alaykum!\n\n"
        "Bizning bot orqali siz *Kreditlardan chiqish kursi*ni xarid qilishingiz mumkin.\n"
        "Kursni sotib olganingizdan so‘ng sizga *30 kunlik yopiq Telegram kanalga* kirish beriladi.\n\n"
        "👇 Quyidagi tugmani bosing:",
        reply_markup=markup,
        parse_mode="Markdown"
    )

# 🧾 Kurs haqida
@dp.callback_query(F.data == "buy_course")
async def show_course(callback: types.CallbackQuery):
    markup = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="💳 To‘lovni amalga oshirish", callback_data="pay")]
    ])
    await callback.message.answer(
        "📚 *Kreditlardan chiqish kursi*\n\n"
        "Narxi: *99 000 so‘m*\n"
        "⏰ Kursni sotib olganingizdan so‘ng sizga *30 kun davomida yopiq Telegram kanalga kirish* imkoniyati beriladi.\n\n"
        "To‘lovni amalga oshirib, skrinshotni yuboring.",
        reply_markup=markup,
        parse_mode="Markdown"
    )

# 💸 После оплаты
@dp.callback_query(F.data == "pay")
async def ask_for_receipt(callback: types.CallbackQuery):
    await callback.message.answer("📸 To‘lov skrinshotini yuboring, iltimos.")
    await callback.answer()

# 🧾 Обработка фото (чек)
@dp.message(F.photo)
async def handle_receipt(message: types.Message):
    await bot.send_message(
        ADMIN_ID,
        f"🧾 Yangi to‘lov!\n"
        f"👤 Foydalanuvchi: @{message.from_user.username or 'Anonim'}\n"
        f"🆔 User ID: {message.from_user.id}"
    )
    await bot.send_photo(ADMIN_ID, message.photo[-1].file_id, caption="Tasdiqlaysizmi?")
    
    markup = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="✅ Tasdiqlash", callback_data=f"approve_{message.from_user.id}")],
        [InlineKeyboardButton(text="❌ Rad etish", callback_data=f"reject_{message.from_user.id}")]
    ])
    await bot.send_message(ADMIN_ID, "Admin tanlovi:", reply_markup=markup)

    await message.answer("✅ To‘lovingiz yuborildi. Admin tasdiqlashini kuting, bu ko‘p vaqt olmaydi 🙂")

# ✅ Админ подтверждает
@dp.callback_query(F.data.startswith("approve_"))
async def approve(callback: types.CallbackQuery):
    user_id = int(callback.data.split("_")[1])
    expire_date = datetime.now() + timedelta(days=30)
    user_access[user_id] = expire_date

    try:
        await bot.send_message(user_id, "🎉 To‘lov tasdiqlandi! Siz 30 kun davomida yopiq kanalga kira olasiz:\n\n👉 https://t.me/+43j3vHFauXhlY2Ji")
    except:
        await callback.message.answer("⚠️ Foydalanuvchiga xabar yuborib bo‘lmadi.")
    
    await callback.message.answer(f"✅ Foydalanuvchi {user_id} kanalga qo‘shildi 30 kunga.")
    await callback.answer()

# ❌ Админ отклоняет
@dp.callback_query(F.data.startswith("reject_"))
async def reject(callback: types.CallbackQuery):
    user_id = int(callback.data.split("_")[1])
    try:
        await bot.send_message(user_id, "❌ Kechirasiz, to‘lov rad etildi. Iltimos, qayta urinib ko‘ring.")
    except:
        await callback.message.answer("⚠️ Foydalanuvchiga xabar yuborib bo‘lmadi.")
    await callback.message.answer(f"🚫 Foydalanuvchi {user_id} to‘lovi rad etildi.")
    await callback.answer()

# 🔁 Проверка на истёкшие доступы
async def check_expired_users():
    while True:
        now = datetime.now()
        for user_id, expire_date in list(user_access.items()):
            if now >= expire_date:
                try:
                    await bot.ban_chat_member(CHANNEL_ID, user_id)
                    await bot.send_message(user_id, "⏰ Sizning 30 kunlik a'zolik muddati tugadi.")
                    del user_access[user_id]
                except Exception:
                    pass
        await asyncio.sleep(3600)  # проверка каждый час

# 🚀 Запуск
async def main():
    asyncio.create_task(check_expired_users())
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
