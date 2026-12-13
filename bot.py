import asyncio
import logging
import os

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.fsm.storage.memory import MemoryStorage

from config import BOT_TOKEN, DB_PATH
from database import db
from database.db import SHOP_ID
from handlers import (
    about,
    admin,
    checkout,
    edit_products,
    payment_methods,
    products,
    profile,
    reviews,
    settings,
    start,
    support,
)


async def main():
    logging.basicConfig(level=logging.INFO)

    os.makedirs(os.path.dirname(DB_PATH) or ".", exist_ok=True)
    await db.init_db()

    dp = Dispatcher(storage=MemoryStorage())
    dp.workflow_data["storage"] = dp.storage

    dp.include_router(admin.router)
    dp.include_router(edit_products.router)
    dp.include_router(payment_methods.router)
    dp.include_router(settings.router)
    dp.include_router(checkout.router)
    dp.include_router(reviews.router)
    dp.include_router(start.router)
    dp.include_router(products.router)
    dp.include_router(profile.router)
    dp.include_router(about.router)
    dp.include_router(support.router)

    bot = Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot, shop_id=SHOP_ID)


if __name__ == "__main__":
    asyncio.run(main())
