from aiogram import Bot, Dispatcher, executor, types
import logging

# сюда вставь свой токен (между кавычками)
TOKEN = "8586166149:AAHFdYa1fPN6wIDLyfOzDR7EnkxHjhUTLi8"

# сюда вставь chat_id группы модераторов
MOD_CHAT_ID = -5073036393

logging.basicConfig(level=logging.INFO)
bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=['start'])
async def start(msg: types.Message):
    await msg.answer("Привет! Отправь фото, видео или текст — я передам модераторам!")

@dp.message_handler(content_types=['text', 'photo', 'video'])
async def handle(msg: types.Message):
    if MOD_CHAT_ID != 0:
        await msg.forward(MOD_CHAT_ID)
        await msg.answer("✅ Отправил твою предложку модераторам!")
    else:
        await msg.answer("❌ Ошибка: не настроен чат модераторов!")

if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)
