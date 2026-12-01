import asyncio
import os

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = 6771695421

bot = Bot(token=TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "👋 سلام!\n\n"
        "به ربات چت ناشناس خوش اومدی.\n"
        "هر پیامی ارسال کنی، برای ادمین ارسال می‌شود."
    )


@dp.message()
async def forward_to_admin(message: Message):
    # اگر خود ادمین پیام داد، چیزی ارسال نکن
    if message.from_user.id == ADMIN_ID:
        return

    if message.text:
        text = (
            f"📨 پیام جدید\n\n"
            f"👤 نام: {message.from_user.full_name}\n"
            f"🆔 {message.from_user.id}\n\n"
            f"💬 {message.text}"
        )

        await bot.send_message(ADMIN_ID, text)
        await message.answer("✅ پیام شما با موفقیت ارسال شد.")


async def main():
    print("Bot Started...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())