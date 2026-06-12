import asyncio
import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart
from aiogram.utils.keyboard import ReplyKeyboardBuilder

# Настройка логирования для отслеживания работы бота в консоли
logging.basicConfig(level=logging.INFO)

# Ваш API токен встроен прямо в код
BOT_TOKEN = "8942708371:AAGnjcq18gE-8jcam2XTBVmTG4JN3Avg8Ak"

# Инициализация бота и диспетчера
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


# Функция для создания главного меню (Reply-клавиатура)
def get_main_keyboard():
    builder = ReplyKeyboardBuilder()
    builder.add(types.KeyboardButton(text="О нас"))
    builder.add(types.KeyboardButton(text="Направления"))
    builder.add(types.KeyboardButton(text="Контакты"))
    # Разметка кнопок: 2 кнопки в первом ряду, 1 кнопка во втором
    builder.adjust(2, 1)
    return builder.as_markup(resize_keyboard=True, input_field_placeholder="Төмендегі мәзірден таңдаңыз...")


# Обработчик команды /start
@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    welcome_text = (
        "Түпқараған жастары ботына қош келдіңіз! 👋\n\n"
        "Бұл бот Түпқараған ауданы жастарына арналған ақпараттық платформа.\n\n"
        "🎯 **Біздің мақсатымыз** – Түпқараған жастарының дамуына қолдау көрсету, "
        "жаңа мүмкіндіктер туралы ақпараттандыру және белсенді жастар қауымдастығын қалыптастыру.\n\n"
        "Қажетті ақпаратты алу үшін төмендегі батырмаларды басыңыз:"
    )
    await message.answer(welcome_text, parse_mode="Markdown", reply_markup=get_main_keyboard())


# Обработчик кнопки "О нас"
@dp.message(F.text == "О нас")
async def about_us_handler(message: types.Message):
    about_text = (
        "🏢 **Түпқараған аудандық жастар ресурстық орталығы**\n\n"
        "📌 **Бот арқылы сіз:**\n"
        "• Жастарға арналған мемлекеттік бағдарламалар туралы ақпарат ала аласыз;\n"
        "• Бос жұмыс орындарымен таныса аласыз;\n"
        "• Гранттар, конкурстар және жобалар туралы біле аласыз;\n"
        "• Оқу курстары мен тренингтер жөнінде ақпарат ала аласыз;\n"
        "• Волонтерлік іс-шаралар мен жастар акцияларына қатыса аласыз;\n"
        "• Аудандық жастар ресурстық орталығының жаңалықтарын көре аласыз;\n"
        "• Кеңес алу немесе өтініш қалдыру мүмкіндігіне ие боласыз."
    )
    await message.answer(about_text, parse_mode="Markdown")


# Обработчик кнопки "Направления"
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


# Обработчик кнопки "Контакты"
@dp.message(F.text == "Контакты")
async def contacts_handler(message: types.Message):
    contacts_text = (
        "📞 **Байланыс мәліметтері:**\n\n"
        "📱 **Телефон:** 87002953696\n"
        "✉️ **Email:** tupkaragan.resurs@mail.ru\n"
        "📸 **Instagram:** [Tupkaragan.zhastar](https://instagram.com/Tupkaragan.zhastar)\n\n"
        "📍 **Мекен-жайы:** Түпқараған аудандық жастар ресурстық орталығы"
    )
    await message.answer(contacts_text, parse_