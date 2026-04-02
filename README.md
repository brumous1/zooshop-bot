# 🛍 ZooShop Bot

> Telegram-бот интернет-магазина зоотоваров с каталогом, корзиной и оформлением заказа

![Preview](screenshots/preview.png)

[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=flat&logo=python&logoColor=white)](https://python.org)
[![aiogram](https://img.shields.io/badge/aiogram-3.13-2CA5E0?style=flat&logo=telegram&logoColor=white)](https://aiogram.dev)
[![SQLite](https://img.shields.io/badge/SQLite-aiosqlite-003B57?style=flat&logo=sqlite&logoColor=white)](https://sqlite.org)

---

## Что умеет

- **Каталог** — 3 категории, 12 товаров с ценами и описанием
- **Корзина** — добавление, удаление товаров, очистка
- **Оформление заказа** — имя, телефон, адрес доставки
- **История заказов** — последние 5 заказов пользователя
- **FSM** — правильное состояние для каждого шага
- **SQLite** — все заказы сохраняются в базу

---

## Каталог товаров

| Категория | Кол-во | Пример |
|-----------|--------|--------|
| 🍖 Корм | 4 товара | Royal Canin, Purina, Happy Jungle |
| 🎾 Игрушки | 4 товара | Удочка, Kong, Беговое колесо |
| 🎀 Аксессуары | 4 товара | Шлейка, GPS ошейник, Автопоилка |

---

## Как устроен

```
zooshop_bot/
├── bot.py                    # Запуск, сборка роутеров
├── database.py               # Заказы в SQLite
├── keyboards.py              # Каталог, товары, корзина
├── data/
│   └── products.py           # База товаров
├── handlers/
│   ├── start.py              # /start, контакты
│   ├── catalog.py            # Просмотр каталога
│   └── cart.py               # Корзина + FSM оформления
├── .env.example
└── requirements.txt
```

---

## Быстрый старт

```bash
git clone https://github.com/brumous1/zooshop-bot
cd zooshop-bot

pip install -r requirements.txt

cp .env.example .env
# Вставьте токен от @BotFather в .env

python bot.py
```

---

## Стек

| Технология | Зачем |
|-----------|-------|
| `aiogram 3.13` | Telegram Bot API |
| `FSM + MemoryStorage` | Состояние корзины и оформления |
| `aiosqlite` | Сохранение заказов |
| `python-dotenv` | Конфигурация через .env |

---

## Флоу покупки

```
/start → Главное меню
  → 🛍 Каталог → Категория → Товар → 🛒 В корзину
  → 🛒 Корзина → ✅ Оформить заказ
    → Имя → Телефон → Адрес
    → ✅ Заказ оформлен! (сохранён в БД)
```

---

*Часть портфолио — [github.com/brumous1](https://github.com/brumous1)*
