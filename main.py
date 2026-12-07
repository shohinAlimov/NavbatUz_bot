from os import getenv # to get token from .env file
import asyncio # help us to create various async functions
from aiogram import Bot, Dispatcher
from dotenv import load_dotenv
from handlers.routes import router

load_dotenv()
TOKEN = getenv("BOT_TOKEN")
if not TOKEN:
    raise RuntimeError("BOT_TOKEN not found. Check your .env file.")
bot = Bot(TOKEN)

dp = Dispatcher()
dp.include_router(router)

async def main():
    print("Starting bot...")
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())