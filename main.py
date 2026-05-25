from aiogram import Bot, Dispatcher
from aiogram.types import (
    Message,
    ReplyKeyboardMarkup,
    KeyboardButton
)
from aiogram.filters import CommandStart
import asyncio

# =========================================
# TOKEN
# =========================================

TOKEN = "8869390183:AAGMRdm16VIe7dG9kRc_fhWmh88qKBeYvn4"

# =========================================
# BOT
# =========================================

bot = Bot(token=TOKEN)
dp = Dispatcher()

# =========================================
# ASOSIY MENU (2 QATORLI)
# =========================================

menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="📚 Китоблар"),
            KeyboardButton(text="🎓 Курслар")
        ],
        [
            KeyboardButton(text="🎥 Очиқ дарслар"),
            KeyboardButton(text="🌿 Дорилар")
        ],
        [
            KeyboardButton(text="📞 Онлайн консультация")
        ]
    ],
    resize_keyboard=True
)

# =========================================
# KITOBLAR MENU
# =========================================

books_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📘 Бошланғич табобат асослари")],
        [KeyboardButton(text="📙 Руҳий табобат")],
        [KeyboardButton(text="📕 Қабзият китобчаси")],
        [KeyboardButton(text="⬅️ Орқага")]
    ],
    resize_keyboard=True
)

# =========================================
# KURSLAR MENU
# =========================================

courses_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🌿 Мизож курси")],
        [KeyboardButton(text="🩺 Табобат асослари, хижома ва гирудотерапия")],
        [KeyboardButton(text="📖 Китоб Аш Шифо")],
        [KeyboardButton(text="📚 Тиб қонунлари модуллари")],
        [KeyboardButton(text="🧠 Илмни ўрганиш ҳақида илм")],
        [KeyboardButton(text="⬅️ Орқага")]
    ],
    resize_keyboard=True
)

# =========================================
# START
# =========================================

@dp.message(CommandStart())
async def start(message: Message):

    await message.answer(
        "🌿 Ассалому алайкум!\n\n"
        "Ibn Sino Academy ботга хуш келибсиз.\n\n"
        "📚 Китоблар\n"
        "🎓 Онлайн курслар\n"
        "🎥 Очиқ дарслар\n"
        "🌿 Табиий дорилар\n"
        "📞 Онлайн консультация",
        reply_markup=menu
    )

# =========================================
# BUTTONLAR
# =========================================

@dp.message()
async def buttons(message: Message):

    # =====================================
    # KITOBLAR
    # =====================================

    if message.text == "📚 Китоблар":

        await message.answer(
            "📚 Китоблар бўлими",
            reply_markup=books_menu
        )

    elif message.text == "📘 Бошланғич табобат асослари":

        await message.answer(
            "📘 Бошланғич табобат асослари\n\n"
            "📄 PDF китоб\n"
            "✍️ Муаллиф: Файзуллаев Ф.Ф.\n\n"
            "💰 Нархи: 70 000 сўм\n\n"
            "💳 Карта:\n"
            "5614 6814 2905 6694\n\n"
            "📩 Чек:\n"
            "@ibn_sina_tib"
        )

    elif message.text == "📙 Руҳий табобат":

        await message.answer(
            "📙 Руҳий табобат\n\n"
            "📄 PDF китоб\n"
            "✍️ Муаллиф: Абу Бакр Ар Розий\n"
            "📝 Таржима ва таҳрир:\n"
            "Файзуллаев Ф.Ф.\n\n"
            "💰 Нархи: 35 000 сўм\n\n"
            "💳 Карта:\n"
            "5614 6814 2905 6694\n\n"
            "📩 Чек:\n"
            "@ibn_sina_tib"
        )

    elif message.text == "📕 Қабзият китобчаси":

        await message.answer(
            "📕 Қабзият китобчаси\n\n"
            "📄 PDF китоб\n"
            "✍️ Муаллиф: Файзуллаев Ф.Ф.\n\n"
            "💰 Нархи: 20 000 сўм\n\n"
            "💳 Карта:\n"
            "5614 6814 2905 6694\n\n"
            "📩 Чек:\n"
            "@ibn_sina_tib"
        )

    # =====================================
    # KURSLAR
    # =====================================

    elif message.text == "🎓 Курслар":

        await message.answer(
            "🎓 Курслар бўлими",
            reply_markup=courses_menu
        )

    elif message.text == "🌿 Мизож курси":

        await message.answer(
            "🌿 Мизож курси\n\n"
            "📚 Видеодарслар курси\n\n"
            "👨‍🎓 Талаба тарифи — 69 000 сўм\n"
            "👨‍⚕️ Амалиётчи тарифи — 129 000 сўм\n"
            "🏛 Мутахассис тарифи — 199 000 сўм\n\n"
            "🎥 Telegram видеодарслар группаси\n\n"
            "💳 Карта:\n"
            "5614 6814 2905 6694\n\n"
            "📩 Чек:\n"
            "@ibn_sina_tib"
        )

    elif message.text == "🩺 Табобат асослари, хижома ва гирудотерапия":

        await message.answer(
            "🩺 Табобат асослари, хижома ва гирудотерапия\n\n"
            "📚 3 ойлик онлайн курс\n\n"
            "🎥 Жонли дарслар\n"
            "🩸 Хижома\n"
            "🪱 Гирудотерапия\n"
            "📖 Табобат асослари\n\n"
            "💰 Нархи: 3 000 000 сўм\n\n"
            "💳 Карта:\n"
            "5614 6814 2905 6694\n\n"
            "📩 Чек:\n"
            "@ibn_sina_tib"
        )

    elif message.text == "📖 Китоб Аш Шифо":

        await message.answer(
            "📖 Китоб Аш Шифо\n\n"
            "⏳ Тайёрланмоқда."
        )

    elif message.text == "📚 Тиб қонунлари модуллари":

        await message.answer(
            "📚 Тиб қонунлари модуллари\n\n"
            "⏳ Тайёрланмоқда."
        )

    elif message.text == "🧠 Илмни ўрганиш ҳақида илм":

        await message.answer(
            "🧠 Илмни ўрганиш ҳақида илм\n\n"
            "⏳ Тайёрланмоқда."
        )

    # =====================================
    # OCHIQ DARSLAR
    # =====================================

    elif message.text == "🎥 Очиқ дарслар":

        await message.answer(
            "🎥 Очиқ дарслар\n\n"
            "📚 Канал:\n"
            "https://t.me/tib_darslari\n\n"
            "📌 Дарслар рўйхати:\n"
            "https://t.me/tib_darslari/10799"
        )

    # =====================================
    # DORILAR
    # =====================================

    elif message.text == "🌿 Дорилар":

        await message.answer(
            "🌿 Табиий дорилар\n\n"
            "👶 Болалар ва катталар учун\n"
            "🌿 Табиий гиёҳлар асосида\n"
            "🩺 Шамоллаш ва йўтал учун маҳсулотлар"
        )

        # ASPIDEL

        await message.answer(
            "🧴 Аспидел-AS\n\n"
            "🌿 Табиий гиёҳлар асосида тайёрланган эритма\n\n"
            "👶 Чақалоқлардан катталаргача мос\n\n"
            "🩺 Шамоллаш ва иситмани назорат қилишда ёрдам беради\n\n"
            "😋 Таъми яхши\n\n"
            "💰 Нархи: 35 000 сўм\n\n"
            "🖼 Расм ва батафсил:\n"
            "https://t.me/Zaytunmedtib_xizmatlari/29/1659\n\n"
            "📩 Буюртма:\n"
            "@ibn_sina_tib"
        )

        # KASHLOTIB

        await message.answer(
            "🌿 Кашлотиб\n\n"
            "🌿 Табиий гиёҳлар асосида тайёрланган\n\n"
            "👶 Чақалоқлар, болалар ва катталар учун\n\n"
            "🩺 Шамоллаш, йўтал, иситма ва бурун битишида\n\n"
            "💰 Нархи: 35 000 сўм\n\n"
            "🖼 Расм ва батафсил:\n"
            "https://t.me/Zaytunmedtib_xizmatlari/29/1601\n\n"
            "📩 Буюртма:\n"
            "@ibn_sina_tib"
        )

        # VIROBAKTOL

        await message.answer(
            "💊 Виробактол\n\n"
            "🌿 Табиий гиёҳлардан тайёрланган балзам\n\n"
            "🩺 Шамоллаш, йўтал ва сил касаллигида\n\n"
            "👶 Болалар ва катталар учун\n\n"
            "💰 Балзам: 70 000 сўм\n"
            "💰 Таблетка: 90 000 сўм\n\n"
            "🖼 Расм ва батафсил:\n"
            "https://t.me/Zaytunmedtib_xizmatlari/29/2716\n\n"
            "📩 Буюртма:\n"
            "@ibn_sina_tib"
        )

        # YUPTAL PLUS

        await message.answer(
            "🫁 Йўптал Плюс\n\n"
            "🌿 Гиёҳлардан иборат кучли настойка\n\n"
            "🩺 Ўткир респиратор инфекциялар ва шамоллашда\n\n"
            "👦 5 ёшдан катталар учун\n\n"
            "⚠️ Таъми аччиқ, таъсири кучли\n\n"
            "💰 Нархи: 70 000 сўм\n\n"
            "🖼 Расм ва батафсил:\n"
            "https://t.me/Zaytunmedtib_xizmatlari/29/2315\n\n"
            "📩 Буюртма:\n"
            "@ibn_sina_tib"
        )

    # =====================================
    # ONLINE KONSULTATSIYA
    # =====================================

    elif message.text == "📞 Онлайн консультация":

        await message.answer(
            "📞 Онлайн консультация\n\n"
            "💰 Нархи: 200 000 сўм\n\n"
            "🩺 3 кун ичида:\n"
            "• бемор ҳолати ўрганилади\n"
            "• онлайн кўрик қилинади\n"
            "• даволаш чоралари белгиланади\n\n"
            "⚠️ Агар онлайн даволаш имкони бўлмаса:\n"
            "190 000 сўм қайтариб берилади.\n\n"
            "💳 Карта:\n"
            "5614 6814 2905 6694\n\n"
            "📩 Чек:\n"
            "@ibn_sina_tib"
        )

    # =====================================
    # ORQAGA
    # =====================================

    elif message.text == "⬅️ Орқага":

        await message.answer(
            "🏠 Асосий меню",
            reply_markup=menu
        )

# =========================================
# MAIN
# =========================================

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())