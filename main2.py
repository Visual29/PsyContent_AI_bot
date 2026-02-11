import asyncio
import os  # Добавь это обязательно!
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from groq import Groq

# ТЕПЕРЬ МЫ НЕ ПИШЕМ КЛЮЧИ ТУТ, А БЕРЕМ ИХ ИЗ СИСТЕМЫ
BOT_TOKEN = os.getenv("BOT_TOKEN")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

client = Groq(api_key=GROQ_API_KEY)
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()
# ... остальной код без изменений ...


SYSTEM_PROMPT = (
    "Ты — эксперт-психиатр, сомнолог. Пиши на русском языке. "
    "Тон: эмпатичный, профессиональный. Структура: заголовок, боль, решение, призыв."
)

@dp.message()
async def handle_ai(message: types.Message):
    wait = await message.answer("🚀 Groq генерирует текст...")
    try:
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": message.text}
            ]
        )
        # ВОТ ТУТ ПРАВКА:
        await wait.edit_text(completion.choices[0].message.content)
    except Exception as e:
        print(f"Детальная ошибка: {e}")
        await wait.edit_text("❌ Ошибка лимитов. Попробуй через минуту.")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())

