import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# Вставьте токен, полученный от @BotFather
TOKEN = "9252025333:AAHBirbhMVfhiB7Ycjb9LZSfj3WSuXaaHAs"
bot = telebot.TeleBot(TOKEN)

# Сценарий из 5 сообщений (4 с кнопкой "Далее" + 1 финальное без кнопок)
STEPS = [
    {
        "photo": "photo1.jpg",
        "text": "Хочу поделиться своим сокровенным опытом о том, как уже довольно долгое время меня преследуют совпадения. Они касаются одного известного человека. Дмитрия Мельникова... Всё началось весной. По ряду причин коммуникация была осложнена, и казалось, что выхода нет. Но стоило лишь на мгновение перестать о нем думать, как вселенная тут же отправляла напоминания."
    },
    {
        "photo": "photo2.jpg",
        "text": "Я решил, что пора действовать. Пробрался в Москву, достал его адрес и тайно заселился в его квартире. И тут началось самое интересное. Во-первых, я очень люблю кофе. И как только утром мне хотелось кофе, он тут же его готовил."
    },
    {
        "photo": "photo3.jpg",
        "text": "Дальше - больше. Мне казалось, что ему очень пойдёт борода. Итог - он начал ходить с бородой."
    },
    {
        "photo": "photo4.jpg",
        "text": "У меня есть пагубная привычка, я курю... Но как оказалось, он курит тоже. Скажу больше! Каждый раз, когда он курит - у него такая же электронка, как у меня. Перед добивкой слабонервным лучше присесть. Жидкости одинаковые тоже."
    },
    {
        "photo": "photo5.jpg",
        "text": "В последнее время он особенно полюбил пельмени. Мало кто знает: я тоже. Но я не просто их люблю - я родился на родине пельменей"
    },
    {
        "photo": "photo6.jpg",
        "text": "Совпадений ещё очень много, но мой креатив, как и 2026 год, подходит к концу. Что хочу сказать: спасибо тебе за то, что сделал этот год особенным. Ты - лучшее, что со мной случилось в 2026. Пусть новый год принесет тебе море ярких эмоций и красок, а все плохое остнется в уходящем. Люблю тебя! P.S. Загляни под ёлочку и в холодильник."
    }
]


def get_keyboard(step_index):
    """Возвращает кнопку 'Далее' для первых 4 шагов и None для последнего."""
    if step_index + 1 < len(STEPS):
        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton("Далее", callback_data=f"step_{step_index + 1}"))
        return markup
    return None


def send_step(chat_id, step_index):
    """Отправляет фото с подписью и кнопкой для выбранного шага."""
    step = STEPS[step_index]
    with open(step["photo"], "rb") as photo_file:
        bot.send_photo(
            chat_id=chat_id,
            photo=photo_file,
            caption=step["text"],
            reply_markup=get_keyboard(step_index),
            parse_mode="HTML"  # Позволяет использовать <b>жирный</b> и <i>курсив</i>
        )


@bot.message_handler(commands=["start"])
def handle_start(message):
    # Реакция на нажатие кнопки "Начать"
    send_step(message.chat.id, 0)


@bot.callback_query_handler(func=lambda call: call.data.startswith("step_"))
def handle_next(call):
    # Убираем кнопку у предыдущего сообщения, чтобы оно осталось в истории без активных кнопок
    bot.edit_message_reply_markup(
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        reply_markup=None
    )

    # Отправляем следующий шаг
    next_index = int(call.data.split("_")[1])
    send_step(call.message.chat.id, next_index)

    # Убираем индикатор загрузки на кнопке
    bot.answer_callback_query(call.id)


if __name__ == "__main__":
    print("Бот успешно запущен!")
    bot.infinity_polling()
