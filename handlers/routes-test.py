import asyncio

from aiogram import Router
from aiogram.exceptions import TelegramBadRequest
from aiogram.filters import Command
from aiogram.types import Message, FSInputFile
from enums import Commands

# FSInputFile - take the file from our project

"""
What: Here we are using state machine called FSM or Finite State Machine. 
Why: It helps the Telegram bot to remember at which stage of scenario it is, and answer according to it. 
"""


router = Router()

# ----

import aiohttp
import html

async def fetch_product(product_id):
    url = f"https://fakestoreapi.com/products/{product_id}"
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as resp:
            if resp.status == 404:
                return None

            data = await resp.json()
            return data
# ----

@router.message(Command(Commands.START))
async def start(message: Message):
    await message.answer(
        "Hello, I am simple shopping bot!\nEnter command: /product ID\n\nExample: <b>/product 1</b>"
            , parse_mode="HTML"
    )


@router.message(Command(Commands.PRODUCT))
async def get_product(message: Message):
    parts = message.text or ""
    parts = parts.strip().split()

    if len(parts) != 2:
        await message.answer("Try again. example /product 1")
        return

    product_id = parts[1]

    if not product_id.isdigit():
        await message.answer("Try again. ID should be numeric.")
        return


    await message.answer(f"Searching for the product. ID: {product_id}")

    product = None
    try:
        product = await fetch_product(int(product_id))
    except (aiohttp.ClientError, asyncio.TimeoutError):
        await message.answer("Unable to access to the server!")

    if product is None:
        await message.answer("Don't have this product!")
        return

    title = product.get("title", "Untitled")
    price = product.get("price", "-")
    description = product.get("description", "No description")
    category = product.get("category", "No category")
    image = product.get("image")

    # html.escape() - ignores <, * or etc. inside the plain text. No need to put price inside it.
    text = (
        f"<b>{html.escape(title)}\n\n</b>"
        f"Category: <b>{html.escape(category)}</b>\n\n"
        f"Price: <b>{price}</b>\n\n"
        f"{html.escape(description)}"
    )

    if len(text) > 1024:
        text = text[:1020] + "..."

    no_photo_placeholder = FSInputFile("./files/no-photo-placeholder.png")

    if image:
        # try to download the photo first, if no, exception will work => show only text.
        try:
            await message.answer_photo(photo=image, caption=text, parse_mode="HTML")
        except TelegramBadRequest:
            await message.answer_photo(photo=no_photo_placeholder, caption=text, parse_mode="HTML")
    else:
        await message.answer(text, parse_mode="HTML")

#
# @router.message(Command(Commands.CANCEL))
# async def cancel_form(message:Message, state:FSMContext):
#     await state.clear()
#     await message.answer("Form is cancelled!")
#
# @router.message(Form.name, F.text)
# async def process_name(message: Message, state: FSMContext):
#     await state.update_data(name=message.text)
#
#     await message.answer("Great!\nNow enter your age:")
#     await state.set_state(Form.age)
#
# @router.message(Form.age, F.text)
# async def process_age(message: Message, state: FSMContext):
#     text = message.text or ""
#     if not text.isdigit():
#         await message.answer("Age must be an integer")
#         return
#
#     if int(text) < 1 or int(text) > 100:
#         await message.answer("Age must be between 1 and 100")
#         return
#
#     await state.update_data(age=int(text))
#
#     await message.answer("Great!\nNow enter your email:")
#     await state.set_state(Form.email)
#
# @router.message(Form.email, F.text)
# async def process_email(message: Message, state: FSMContext):
#     email_text = message.text or ""
#     if "@" not in email_text or "." not in email_text:
#         await message.answer("Incorrect email")
#         return
#
#     await state.update_data(email=email_text)
#
#     data = await state.get_data()
#     name = data["name"]
#     age = data["age"]
#     email= data["email"]
#
#     await message.answer(f"Your form is ready!\nName: {name}\n Age: {age}\nEmail: {email}")
#     await state.clear()
#
# @router.message(F.photo)
# async def process_photo(message: Message):
#     if message.photo is None:
#         return
#     photo = message.photo[-1] # take the first photo
#     file_id = photo.file_id # id of the file
#
#     await message.answer(
#         f"You sent the photo\nID photo: <code>{file_id}</code>",
#             parse_mode="HTML"
#     )
#
#     await message.answer_photo(file_id, caption="Here is your photo")
#
#
# @router.message(F.video)
# async def process_video(message: Message):
#     video = message.video # take the first photo
#     if video is None:
#         return
#     file_id = video.file_id # id of the file
#     duration = video.duration
#
#     await message.answer(
#         f"You sent the video\nID video: <code>{file_id}</code>\nDuration: <code>{duration}</code>",
#             parse_mode="HTML"
#     )
#
#     await message.answer_video(file_id, caption="Here is your video")
#
# @router.message(F.animation)
# async def process_animation(message: Message):
#     animation = message.animation
#     if animation is None:
#         return
#
#     await message.answer(
#         f"You sent the animation\nID Animation: <code>{animation.file_id}</code>",
#             parse_mode="HTML"
#     )
#
#     await message.answer_animation(animation.file_id, caption="Here is your animation")
#
# @router.message(F.document)
# async def process_animation(message: Message, bot: Bot):
#     document = message.document
#     if document is None:
#         return
#
#     file_id = document.file_id
#
#     file = await bot.get_file(file_id)
#
#     if file.file_path is None:
#         await message.answer("Could not get the file")
#         return
#
#
#     local_path = f"downloads/{document.file_name}"
#
#     await bot.download_file(file_path=file.file_path, destination=local_path)
#
#     await message.answer("File is saved")
#
# @router.message(Command(Commands.FILE))
# async def send_file(message:Message):
#     file = FSInputFile("files/example.txt")
#
#     await message.answer_document(file)

from aiogram import Router,F
from aiogram.filters import Command
from aiogram.types import Message
from enums import Commands
import aiosqlite

# -----
# Functions for working with database SQLite

# SQLite will save all data in one file
DB_NAME = "db.sql"

# init the database
async def init_db():
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY, 
            full_name TEXT,
            age INTEGER
        )
        """)

        await db.commit() # commit it to the db, or save changes

async def add_user(full_name, age):
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute("INSERT INTO users (full_name, age) VALUES(?,?)", (full_name, age))
        await db.commit()

async def get_users():
    async with aiosqlite.connect(DB_NAME) as db:
        cursor = await db.execute("SELECT full_name, age FROM users")
        result = await cursor.fetchall() # fetch all info from users/db
        return result

# PRIMARY KEY - automated filling
# -----

router = Router()

@router.message(Command(Commands.START))
async def process_start(message: Message):
    await init_db()
    await message.answer("Hello!\nWrite the command: /reg AGE")


@router.message(Command(Commands.REG))
async def process_start(message: Message):
    text = message.text or ""
    text = text.strip().split()

    if len(text)!= 2 or not text[1].isdigit():
        await message.answer("Enter correct command!")
        return

    user = message.from_user

    if user is None:
        return

    await add_user(full_name=user.full_name, age=int(text[1]))

    await message.answer("DONE!")

@router.message(Command(Commands.USERS))
async def process_get_users(message: Message):
    users = await get_users()

    if not users:
        await message.answer("No users in database!")
        return

    text = "Users in database:\n\n"
    for full_name, age in users:
        text += f"{full_name} - <code>{age}</code>\n"

    await message.answer(text, parse_mode="HTML")

