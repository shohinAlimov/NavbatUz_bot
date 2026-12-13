import asyncio

from aiogram import Router,F
from aiogram.filters import Command
from aiogram.types import Message
from enums import Commands
from aiogram import Bot
router = Router()

# in set can not be copies.
subscribers = set()

async def notifier(bot: Bot):
    while True:
        if subscribers:
            for user_id in list(subscribers):
                try:
                    await bot.send_message(user_id, "Ваше стандартное сообщение!")
                except Exception:
                    pass
        await asyncio.sleep(10)

@router.message(Command(Commands.START))
async def process_start(message: Message):
    await message.answer(
        "Привет!\n"
        "Я могу помочь с рассылкой!\n\n"
        "Команды:\n"
        "/subscribe - подписаться на уведомления\n"
        "/unsubscribe - отписка\n"
        "/subscribers - список подписчиков"
    )

@router.message(Command(Commands.SUBSCRIBE))
async def process_subscribe(message: Message):
    if not message.from_user:
        return

    user_id = message.from_user.id
    subscribers.add(user_id)

    await message.answer("Вы подписались!")

@router.message(Command(Commands.UNSUBSCRIBE))
async def process_unsubscribe(message: Message):
    if not message.from_user:
        return

    user_id = message.from_user.id
    subscribers.discard(user_id)

    await message.answer("Вы отписались от подписки!")


@router.message(Command(Commands.SUBSCRIBERS))
async def process_subscribers(message: Message):
    if not subscribers:
        await message.answer("Пока никого нет!")
        return

    text = "Подписчики:\n"
    for uid in subscribers:
        text += f"{uid}\n"

    await message.answer(f"{text}")

#pip freeze > requirements.txt