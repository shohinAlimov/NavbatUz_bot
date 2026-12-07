from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import (
    Message,
    CallbackQuery,
    ReplyKeyboardMarkup,
    KeyboardButton,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)

router = Router()

def get_main_reply_keyboard():
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="/about")],
            [KeyboardButton(text="Goo"), KeyboardButton(text="Help")],
        ],
        resize_keyboard=True,
    )

    return keyboard

def get_main_inline_keyboard():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Open website", url="https://google.com")],
            [InlineKeyboardButton(text="More", callback_data="info_more")],
        ]
    )

    return keyboard

@router.callback_query(lambda c: c.data == "info_more")
async def process_more_info(callback:CallbackQuery):
    await callback.message.answer("Here is the more information")
    await callback.answer()

@router.message(Command("start"))
@router.message(F.text.lower() == "goo")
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
        reply_markup=get_main_reply_keyboard(),
    )

@router.message(Command("about"))
async def about_func(message:Message):
    await message.answer(f"About this bot. Your name is: {message.from_user.first_name}",
                         reply_markup=get_main_inline_keyboard())

@router.message()
async def text_func(message:Message):
    await message.answer("Some text")
