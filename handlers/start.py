from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import CommandStart
from keyboards import main_menu

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        f"🛍 Привет, {message.from_user.first_name}!\n\n"
        "Добро пожаловать в <b>ZooShop</b> — магазин для ваших питомцев!\n\n"
        "🍖 Корм · 🎾 Игрушки · 🎀 Аксессуары\n\n"
        "Выбирайте товары, добавляйте в корзину и оформляйте заказ прямо здесь.",
        reply_markup=main_menu()
    )


@router.message(F.text == "📞 Контакты")
async def contacts(message: Message):
    await message.answer(
        "📞 <b>ZooShop</b>\n\n"
        "🏠 Самовывоз: ул. Зоологическая, 7\n"
        "📦 Доставка по городу: бесплатно от 1500 ₽\n"
        "📞 Телефон: +7 (999) 765-43-21\n"
        "🕐 Режим работы: Пн–Вс 9:00–21:00"
    )
