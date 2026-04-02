from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from data.products import PRODUCTS
from keyboards import cart_kb, main_menu
from database import save_order, get_user_orders

router = Router()


def find_product(product_id):
    for cat in PRODUCTS.values():
        for p in cat:
            if p["id"] == product_id:
                return p
    return None


class CheckoutFSM(StatesGroup):
    entering_name = State()
    entering_phone = State()
    entering_address = State()


def format_cart(cart):
    if not cart:
        return "🛒 Корзина пуста."
    text = "🛒 <b>Ваша корзина:</b>\n\n"
    total = 0
    for item in cart:
        text += f"• {item['name']} — {item['price']} ₽\n"
        total += item["price"]
    text += f"\n💰 <b>Итого: {total} ₽</b>"
    return text


@router.callback_query(F.data.startswith("addcart_"))
async def add_to_cart(callback: CallbackQuery, state: FSMContext):
    product_id = int(callback.data.replace("addcart_", ""))
    p = find_product(product_id)

    data = await state.get_data()
    cart = data.get("cart", [])
    cart.append({"product_id": product_id, "name": p["name"], "price": p["price"]})
    await state.update_data(cart=cart)

    await callback.answer(f"✅ {p['name']} добавлен в корзину!")


@router.message(F.text == "🛒 Корзина")
async def show_cart(message: Message, state: FSMContext):
    data = await state.get_data()
    cart = data.get("cart", [])
    text = format_cart(cart)

    if cart:
        await message.answer(text, reply_markup=cart_kb(cart))
    else:
        await message.answer(text)


@router.callback_query(F.data.startswith("removecart_"))
async def remove_from_cart(callback: CallbackQuery, state: FSMContext):
    product_id = int(callback.data.replace("removecart_", ""))
    data = await state.get_data()
    cart = data.get("cart", [])
    cart = [item for item in cart if item["product_id"] != product_id]
    await state.update_data(cart=cart)

    text = format_cart(cart)
    if cart:
        await callback.message.edit_text(text, reply_markup=cart_kb(cart))
    else:
        await callback.message.edit_text(text)


@router.callback_query(F.data == "clearcart")
async def clear_cart(callback: CallbackQuery, state: FSMContext):
    await state.update_data(cart=[])
    await callback.message.edit_text("🗑 Корзина очищена.")


@router.callback_query(F.data == "checkout")
async def start_checkout(callback: CallbackQuery, state: FSMContext):
    await callback.message.answer("📝 Введите ваше имя для оформления заказа:")
    await state.set_state(CheckoutFSM.entering_name)


@router.message(CheckoutFSM.entering_name)
async def checkout_name(message: Message, state: FSMContext):
    await state.update_data(checkout_name=message.text)
    await message.answer("📞 Введите ваш номер телефона:")
    await state.set_state(CheckoutFSM.entering_phone)


@router.message(CheckoutFSM.entering_phone)
async def checkout_phone(message: Message, state: FSMContext):
    await state.update_data(checkout_phone=message.text)
    await message.answer("🏠 Введите адрес доставки:")
    await state.set_state(CheckoutFSM.entering_address)


@router.message(CheckoutFSM.entering_address)
async def checkout_address(message: Message, state: FSMContext):
    data = await state.get_data()
    cart = data.get("cart", [])
    total = sum(item["price"] for item in cart)

    await save_order(
        user_id=message.from_user.id,
        username=message.from_user.username,
        owner_name=data["checkout_name"],
        phone=data["checkout_phone"],
        address=message.text,
        items=cart,
        total=total
    )

    await state.update_data(cart=[], checkout_name=None, checkout_phone=None)
    await state.set_state(None)

    await message.answer(
        f"✅ <b>Заказ оформлен!</b>\n\n"
        f"👤 Имя: {data['checkout_name']}\n"
        f"📞 Телефон: {data['checkout_phone']}\n"
        f"🏠 Адрес: {message.text}\n"
        f"💰 Сумма: <b>{total} ₽</b>\n\n"
        "Мы свяжемся с вами в ближайшее время для подтверждения! 🐾",
        reply_markup=main_menu()
    )


@router.message(F.text == "📦 Мои заказы")
async def my_orders(message: Message):
    orders = await get_user_orders(message.from_user.id)
    if not orders:
        await message.answer("📦 У вас пока нет заказов.")
        return

    text = "📦 <b>Ваши последние заказы:</b>\n\n"
    for i, order in enumerate(orders, 1):
        items_text = ", ".join(item["name"] for item in order["items"])
        text += (
            f"<b>Заказ {i}</b>\n"
            f"🛍 {items_text}\n"
            f"💰 {order['total']} ₽\n"
            f"📅 {order['date'][:10]}\n\n"
        )
    await message.answer(text)
