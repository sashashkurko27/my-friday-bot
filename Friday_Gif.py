import asyncio
import random
from datetime import datetime, timedelta
from aiogram import Bot, Dispatcher
from aiogram.types import FSInputFile  # Импорт для отправки файла с компьютера
from apscheduler.schedulers.asyncio import AsyncIOScheduler

# ================= НАСТРОЙКИ БОТА =================
API_TOKEN = '8914199662:AAGsbG4d68Kfwf7-n09mpPUOV63aGLky9-g'  # Замените на ваш токен!
GROUP_CHAT_ID = -5180176333  # ID вашей группы уже на месте
# ==================================================

bot = Bot(token=API_TOKEN)
dp = Dispatcher()
scheduler = AsyncIOScheduler()


async def send_friday_gif():
    """Функция отправки вашей личной гифки напрямую из папки"""
    try:
        # Указываем файл, который лежит в папке проекта
        local_gif = FSInputFile("1.mp4")
        await bot.send_animation(chat_id=GROUP_CHAT_ID, animation=local_gif)
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Гифка успешно отправлена!")
    except Exception as e:
        print(f"Ошибка при отправке: {e}")


def schedule_random_delivery():
    """Срабатывает каждую пятницу в 6:40 и выбирает случайное время до 13:00"""
    now = datetime.now()

    # С 6:40 до 13:00 ровно 380 минут
    random_minutes = random.randint(0, 380)

    # Точка старта — пятница, 06:40 утра
    start_time = now.replace(hour=6, minute=40, second=0, microsecond=0)
    run_time = start_time + timedelta(minutes=random_minutes)

    # Планируем разовую отправку на сегодня
    scheduler.add_job(send_friday_gif, 'date', run_date=run_time)
    print(f"Пятничная гифка запланирована на сегодня в {run_time.strftime('%H:%M:%S')}")


async def main():
    # Каждую пятницу ровно в 06:40 запускаем расчет случайного времени
    scheduler.add_job(schedule_random_delivery, 'cron', day_of_week='fri', hour=6, minute=40)
    scheduler.start()

    print("Бот успешно запущен. Ждем пятницу 06:40...")
    await dp.start_polling(bot)


if __name__ == '__main__':
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        print("Бот остановлен!")
