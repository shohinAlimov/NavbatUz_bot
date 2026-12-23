from os import getenv # to get token from .env file
import asyncio # help us to create various async functions
from aiogram import Bot, Dispatcher
from dotenv import load_dotenv
from handlers.routes import router, notifier











load_dotenv()
TOKEN = getenv("BOT_TOKEN")

if not TOKEN:
    raise RuntimeError("BOT_TOKEN not found. Check your .env file.")
bot = Bot(TOKEN)

dp = Dispatcher()
dp.include_router(router)

async def main():
    # asyncio.create_task(notifier(bot))
    print("Starting bot...")
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message
import serial

import asyncio
import time

token = "9241284230:AAFCNXfPWhfsAxjruRCVGg2HAyqwAN7fx7c"
COM_PORT = "COM4"  # your ESP32 port (Windows: COM5, Linux: /dev/ttyACM0, Mac: /dev/cu.usbmodem...)
BAUD = 115200
ALLOWED_CHAT_ID = None  # e.g. 123456789 ; None = allow everyone

dp = Dispatcher()
bot = Bot(token)

ser = serial.Serial(COM_PORT, BAUD, timeout=1)
time.sleep(2)  # the board may reset when the port opens


def to_ascii(text: str) -> str:
    text = text.replace("\n", " ")
    return "".join(c if 32 <= ord(c) < 127 else "?" for c in text)


def allowed(message: Message) -> bool:
    return ALLOWED_CHAT_ID is None or message.chat.id == ALLOWED_CHAT_ID


@dp.message(CommandStart())
async def process_start(message: Message):
    if not allowed(message):
        await message.answer("Not allowed.")
        return
    await message.answer("Send any text and it will appear on the screen.")


@dp.message()
async def on_text(message: Message):
    if not allowed(message):
        await message.answer("Not allowed.")
        return
    if not message.text:
        return
    ser.write((to_ascii(message.text) + "\n").encode())
    await message.answer("Shown on screen.")


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    print("hgello")
    asyncio.run(main())