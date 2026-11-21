import asyncio
import logging
from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import Command
import yt_dlp
import os
from dotenv import load_dotenv
import glob
load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")
if not TOKEN:
   raise ValueError("Не задана переменная окружения BOT_TOKEN")
logging.basicConfig(level=logging.INFO)
bot = Bot(token=TOKEN)
dp = Dispatcher()
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
   await message.answer(
       "Привет! 👋 Отправь мне ссылку на видео из TikTok, "
       "и я скачаю его для тебя без водяного знака."
   )
@dp.message(F.text.contains("tiktok.com"))
async def download_tiktok(message: types.Message):
   url = message.text.strip()
   processing_msg = await message.answer("⏳ Скачиваю видео, подождите...")
   ydl_opts = {
       'format': 'best',
       'outtmpl': 'downloads/%(id)s.%(ext)s',
       'quiet': True,
   }
   try:
       with yt_dlp.YoutubeDL(ydl_opts) as ydl:
           info = ydl.extract_info(url, download=True)
           video_file = ydl.prepare_filename(info)
       video_input = types.FSInputFile(video_file)
       await message.answer_video(
           video_input,
           caption="✅ Вот ваше видео без водяного знака!"
       )

       await processing_msg.delete()

       for f in glob.glob("downloads/*"):

                os.remove(f)
 
   except Exception as e:
       logging.error(f"Ошибка скачивания: {e}")
       await processing_msg.edit_text("❌ Не удалось скачать видео. Проверьте правильность ссылки.")
async def main():
   await dp.start_polling(bot)
if __name__ == "__main__":
   asyncio.run(main())