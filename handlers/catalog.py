from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from data.products import CATEGORIES, PRODUCTS
from keyboards import categories_kb, products_kb, product_detail_kb

router = Router()

# Поиск продукта по id
def find_product(product_id):
    for cat in PRODUCTS.values():
        for p in cat:
            if p["id"] == product_id:
                return p
    return None


def find_cat_idx_by_product(product_id):
    for i, (cat, products) in enumerate(PRODUCTS.items()):
        for p in products:
            if p["id"] == product_id:
                return i
    return 0


@router.message(F.text == "🛍 Каталог")
async def show_catalog(message: Message):
    await message.answer("Выберите категорию:", reply_markup=categories_kb())


@router.callback_query(F.data.startswith("shopcat_"))
async def show_category(callback: CallbackQuery):
    cat_idx = int(callback.data.replace("shopcat_", ""))
    category = CATEGORIES[cat_idx]
    await callback.message.edit_text(
        f"{category}\n\nВыберите товар:",
        reply_markup=products_kb(cat_idx)
    )


@router.callback_query(F.data == "back_shopcats")
async def back_to_cats(callback: CallbackQuery):
    await callback.message.edit_text("Выберите категорию:", reply_markup=categories_kb())


@router.callback_query(F.data.startswith("product_"))
async def show_product(callback: CallbackQuery):
    product_id = int(callback.data.replace("product_", ""))
    p = find_product(product_id)
    cat_idx = find_cat_idx_by_product(product_id)

    weight = f"\n⚖️ Вес: {p['weight']}" if p.get("weight") else ""
    text = (
        f"{p['emoji']} <b>{p['name']}</b>\n\n"
        f"{p['desc']}{weight}\n\n"
        f"💰 Цена: <b>{p['price']} ₽</b>"
    )
    await callback.message.edit_text(text, reply_markup=product_detail_kb(product_id, cat_idx))
