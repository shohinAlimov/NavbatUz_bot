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

