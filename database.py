import aiosqlite
import json

DB_PATH = "zooshop.db"


async def init_db():
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                username TEXT,
                owner_name TEXT NOT NULL,
                phone TEXT NOT NULL,
                address TEXT NOT NULL,
                items TEXT NOT NULL,
                total INTEGER NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        await db.commit()


async def save_order(user_id, username, owner_name, phone, address, items, total):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            """INSERT INTO orders (user_id, username, owner_name, phone, address, items, total)
               VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (user_id, username, owner_name, phone, address, json.dumps(items, ensure_ascii=False), total)
        )
        await db.commit()


async def get_user_orders(user_id):
    async with aiosqlite.connect(DB_PATH) as db:
        async with db.execute(
            """SELECT owner_name, phone, address, items, total, created_at
               FROM orders WHERE user_id = ? ORDER BY created_at DESC LIMIT 5""",
            (user_id,)
        ) as cursor:
            rows = await cursor.fetchall()
            result = []
            for row in rows:
                result.append({
                    "owner": row[0],
                    "phone": row[1],
                    "address": row[2],
                    "items": json.loads(row[3]),
                    "total": row[4],
                    "date": row[5]
                })
            return result
