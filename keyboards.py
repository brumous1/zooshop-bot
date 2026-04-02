from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
from data.products import CATEGORIES, PRODUCTS


def main_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🛍 Каталог")],
            [KeyboardButton(text="🛒 Корзина"), KeyboardButton(text="📦 Мои заказы")],
            [KeyboardButton(text="📞 Контакты")],
        ],
        resize_keyboard=True
    )


def categories_kb():
    buttons = [[InlineKeyboardButton(text=cat, callback_data=f"shopcat_{i}")]
               for i, cat in enumerate(CATEGORIES)]
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def products_kb(cat_idx):
    category = CATEGORIES[cat_idx]
    products = PRODUCTS[category]
    buttons = []
    for p in products:
        buttons.append([InlineKeyboardButton(
            text=f"{p['emoji']} {p['name']} — {p['price']} ₽",
            callback_data=f"product_{p['id']}"
        )])
    buttons.append([InlineKeyboardButton(text="🔙 Назад", callback_data="back_shopcats")])
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def product_detail_kb(product_id, cat_idx):
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🛒 Добавить в корзину", callback_data=f"addcart_{product_id}")],
        [InlineKeyboardButton(text="🔙 Назад к каталогу", callback_data=f"shopcat_{cat_idx}")],
    ])


def cart_kb(cart):
    buttons = []
    for item in cart:
        buttons.append([InlineKeyboardButton(
            text=f"❌ Убрать: {item['name']}",
            callback_data=f"removecart_{item['product_id']}"
        )])
    buttons.append([InlineKeyboardButton(text="✅ Оформить заказ", callback_data="checkout")])
    buttons.append([InlineKeyboardButton(text="🗑 Очистить корзину", callback_data="clearcart")])
    return InlineKeyboardMarkup(inline_keyboard=buttons)
