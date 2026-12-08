from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message
from forms.user import Form
from aiogram.fsm.context import FSMContext
from enums import Commands
from aiogram import Bot

# FSInputFile - let us take the file from our project
from aiogram.types import FSInputFile

"""
What: Here we are using state machine called FSM or Finite State Machine. 
Why: It helps the Telegram bot to remember at which stage of scenario it is, and answer according to it. 
"""


router = Router()

@router.message(Command(Commands.START))
async def start(message: Message, state: FSMContext):
    await message.answer("Let's start filling out your form!\nFirst, please enter your name:")
    await state.set_state(Form.name)

@router.message(Command(Commands.CANCEL))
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

@router.message(F.photo)
async def process_photo(message: Message):
    photo = message.photo[-1] # take the first photo
    file_id = photo.file_id # id of the file

    await message.answer(
        f"You sent the photo\nID photo: <code>{file_id}</code>",
            parse_mode="HTML"
    )

    await message.answer_photo(file_id, caption="Here is your photo")


@router.message(F.video)
async def process_video(message: Message):
    video = message.video # take the first photo
    file_id = video.file_id # id of the file
    duration = video.duration

    await message.answer(
        f"You sent the video\nID video: <code>{file_id}</code>\nDuration: <code>{duration}</code>",
            parse_mode="HTML"
    )

    await message.answer_video(file_id, caption="Here is your video")

@router.message(F.animation)
async def process_animation(message: Message):
    animation = message.animation

    await message.answer(
        f"You sent the animation\nID Animation: <code>{animation.file_id}</code>",
            parse_mode="HTML"
    )

    await message.answer_animation(animation.file_id, caption="Here is your animation")

@router.message(F.document)
async def process_animation(message: Message, bot: Bot):
    document = message.document
    file_id = document.file_id

    file = await bot.get_file(file_id)
    file_path = file.file_path

    local_path = f"downloads/{document.file_name}"

    await bot.download_file(file_path=file_path, destination=local_path)

    await message.answer("File is saved")

@router.message(Command(Commands.FILE))
async def send_file(message:Message):
    file = FSInputFile("files/example.txt")

    await message.answer_document(file)