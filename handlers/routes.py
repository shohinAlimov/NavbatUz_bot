from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.utils import markdown

router = Router()

@router.message(Command("start"))
async def start_func(message:Message):
    await message.answer(
        "Hello! I am a *simple* bot\n\n_Write /help to see all commands_",
    parse_mode="Markdown",
    )

@router.message(Command("help"))
async def help_func(message:Message):
    await message.answer(
        "Commands:\n<b>/start</b> - start the bot\n/<i>help</i> - list of commands\n/about - about the bot",
        parse_mode="HTML",
    )

@router.message(Command("about"))
async def about_func(message:Message):
    await message.answer(f"About this bot. Your name is: {message.from_user.first_name}")

@router.message()
async def text_func(message:Message):
    await message.answer("Some text")
