from aiogram import Router, F
from aiogram.filters import Command
from aiogram.fsm.state import StatesGroup, State
from aiogram.types import (
    Message,
    CallbackQuery,
    ReplyKeyboardMarkup,
    KeyboardButton,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)
from forms.user import Form
from aiogram.fsm.context import FSMContext

router = Router()

@router.message(Command('start'))
async def start(message: Message, state: FSMContext):
    await message.answer("Let's start filling out your form!\nFirst, please enter your name:")
    await state.set_state(Form.name)

@router.message(Command("cancel"))
async def cancel_form(message:Message, state:FSMContext):
    await state.clear()
    await message.answer("Form is cancelled!")

@router.message(Form.name, F.text)
async def process_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)

    await message.answer("Great!\nNow enter your age:")
    await state.set_state(Form.age)

@router.message(Form.age, F.text)
async def process_age(message: Message, state: FSMContext):
    text = message.text or ""
    if not message.text.isdigit():
        await message.answer("Age must be an integer")
        return

    if int(text) < 1 or int(text) > 100:
        await message.answer("Age must be between 1 and 100")
        return

    await state.update_data(age=int(text))

    await message.answer("Great!\nNow enter your email:")
    await state.set_state(Form.email)

@router.message(Form.email, F.text)
async def process_email(message: Message, state: FSMContext):
    email_text = message.text or ""
    if "@" not in email_text or "." not in email_text:
        await message.answer("Incorrect email")
        return

    await state.update_data(email=email_text)

    data = await state.get_data()
    name = data["name"]
    age = data["age"]
    email= data["email"]

    await message.answer(f"Your form is ready!\nName: {name}\nAge: {age}\nEmail: {email}")
    await state.clear()
