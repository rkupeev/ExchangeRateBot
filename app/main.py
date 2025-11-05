import logging, sys 
import asyncio

from aiogram import Bot, Dispatcher
from aiogram.client.bot import DefaultBotProperties

from app.handlers.start_handler import start_router
from app.core.settings import settings

async def main():
    bot = Bot(token=settings.bot.BOT_TOKEN.get_secret_value())

    dp = Dispatcher()
    dp.include_routers(start_router)

    logging.basicConfig(level=logging.INFO, 
                        stream=sys.stdout)

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
