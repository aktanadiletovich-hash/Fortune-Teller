import asyncio
from random import choice

from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command, CommandObject
from config import token

choices = ("Yes", "No")

bot = Bot(token=token)
dp = Dispatcher()


@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer("Let's guess your fortune... Text me /fortune to guess!..")


@dp.message(Command("fortune"))
async def fortune(message: types.Message, command: CommandObject):
    question = command.args

    if not question:
        await message.answer("I can't tell you your fortune without a question.")
        return

    a = choice(choices)
    if a == "Yes":
        await message.answer(f"I see... a bright answer.. surely its.. {a}!")
    else:
        await message.answer(f"I see... a dark answer.. surely its.. {a}!")

@dp.message()
async def idle(message: types.Message):
    await message.answer("Hm.. doesn't seem like a question.. Text me /fortune to guess!..")


async def main():
    print("Bot is running and waiting for messages!")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())