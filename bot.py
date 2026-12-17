import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters.command import Command

# Включи логирование, чтобы видеть, если что-то пойдет не так
logging.basicConfig(level=logging.INFO)

# Сюда вставь свой токен от @BotFather
BOT_TOKEN = "9024555057:AAHq1zjF8n1H67bJxDLYmzGSITLE8hAqDKM"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Хэндлер на команду /start
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    text = (
        "Привет не узнал меня ? Я Анечка HR, что же ты на письма баран не отвечал ? "
        "Ватсап и телеграмм всё ранишь нужно было, быстро принял офер или рой себе могилу"
    )
    await message.answer(text)

# Запуск процесса поллинга
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
