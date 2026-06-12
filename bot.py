import asyncio
import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart
from aiogram.utils.keyboard import ReplyKeyboardBuilder

# Консулге логтарды шығару
logging.basicConfig(level=logging.INFO)

# Сіздің бот токеніңіз
BOT_TOKEN = "8942708371:AAGnjcq18gE-8jcam2XTBVmTG4JN3Avg8Ak"

# Бот пен диспетчерді инициализациялау
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


# Басты мәзір пернетақтасы
def get_main_keyboard():
    builder = ReplyKeyboardBuilder()
    builder.add(types.KeyboardButton(text="О нас"))
    builder.add(types.KeyboardButton(text="Направления"))
    builder.add(types.KeyboardButton(text="Контакты"))
    builder.adjust(2, 1)
    return builder.as_markup(resize_keyboard=True, input_field_placeholder="Мәзірден бөлімді таңдаңыз...")


# /start командасы
@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    welcome_text = (
        "Түпқараған жастары ботына қош келдіңіз! 👋\n\n"
        "Бұл бот Түпқараған ауданы жастарына арналған ақпараттық платформа.\n\n"
        "🎯 **Біздің мақсатымыз** – Түпқараған жастарының дамуына қолдау көрсету, "
        "жаңа мүмкіндіктер туралы ақпараттандыру және белсенді жастар қауымдастығын қалыптастыру.\n\n"
        "Төмендегі батырмалар арқылы қажетті ақпаратты таңдаңыз:"
    )
    await message.answer(welcome_text, parse_mode="Markdown", reply_markup=get_main_keyboard())


# "О нас" батырмасы
@dp.message(F.text == "О нас")
async def about_us_handler(message: types.Message):
    about_text = (
        "🏢 **Түпқараған аудандық жастар ресурстық орталығы**\n\n"
        "📌 **Бот арқыня сіз:**\n"
        "• Жастарға арналған мемлекеттік бағдарламалар туралы ақпарат ала аласыз;\n"
        "• Бос жұмыс орындарымен таныса аласыз;\n"
        "• Гранттар, конкурстар және жобалар туралы біле аласыз;\n"
        "• Оқу курстары мен тренингтер жөнінде ақпарат ала аласыз;\n"
        "• Волонтерлік іс-шаралар мен жастар акцияларына қатыса аласыз;\n"
        "• Аудандық жастар ресурстық орталығының жаңалықтарын көре аласыз;\n"
        "• Кеңес алу немесе өтініш қалдыру мүмкіндіге ие боласыз."
    )
    await message.answer(about_text, parse_mode="Markdown")


# "Направления" батырмасы
@dp.message(F.text == "Направления")
async def directions_handler(message: types.Message):
    directions_text = (
        "🌱 **Біздің негізгі жұмыс бағыттарымыз:**\n\n"
        "🌳 **Жасыл аймақтар мен Экология:**\n"
        "«Таза Қазақстан» жалпыұлттық бағдарламасы аясында қалалар мен ауылдарды көгалдандыру, "
        "эко-акциялар ұйымдастыру және қоршаған ортаны қорғау мәдениетін қалыптастыру.\n\n"
        "♻️ **Қалдықтарды басқару:**\n"
        "Қоқысты сұрыптау мен қайта өңдеу мәдениетін жастар арасында насихаттау.\n\n"
        "💧 **Су көздерін тазарту:**\n"
        "Өзен-көлдердің, бұлақтар мен Каспий теңізі жағалауларын тұрмыстық қалдықтардан тазарту акциялары."
    )
    await message.answer(directions_text, parse_mode="Markdown")


# "Контакты" батырмасы
@dp.message(F.text == "Контакты")
async def contacts_handler(message: types.Message):
    contacts_text = (
        "📞 **Байланыс мәліметтері:**\n\n"
        "📱 **Телефон:** 87002953696\n"
        "✉️ **Email:** tupkaragan.resurs@mail.ru\n"
        "📸 **Instagram:** [Tupkaragan.zhastar](https://instagram.com/Tupkaragan.zhastar)\n\n"
        "📍 **Мекен-жайы:** Түпқараған аудандық жастар ресурстық орталығы"
    )
    await message.answer(contacts_text, parse_mode="Markdown", disable_web_page_preview=True)


# Іске қосу
async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())