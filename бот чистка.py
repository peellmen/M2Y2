import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

bot = telebot.TeleBot("8320495919:AAHxcOZhqebJqcSt3AiaF6u9s-kVnBkhupw")

@bot.message_handler(commands=['privet'])
def send_asdf(message):
    keys = InlineKeyboardMarkup()
    keys.add(
        InlineKeyboardButton('Бумага', callback_data='1'),
        InlineKeyboardButton('Пластик', callback_data='2'),
        InlineKeyboardButton('Батарейки', callback_data='3')
        )
    bot.send_message(message.chat.id, 'Привет, я бот по информации о мусоре, выбери что хочешь узнать', reply_markup=keys)
@bot.callback_query_handler(func=lambda call: True)
def check(call):
    if call.data == '1':
        bot.answer_callback_query(call.id, 'Бумага состоит в основном из древесной целлюлозы, она разлагается до 2 лет.', show_alert=True)
    elif call.data == '2':
        bot.answer_callback_query(call.id, 'Пластик состоит из искусственного полимера (смолы), состоящего из повторяющихся молекул-мономеров, а также из добавок, которые придают ему необходимые свойства.', show_alert=True)
    elif call.data == '3':
        bot.answer_callback_query(call.id, 'Батарейки состоят из трех основных компонентов: анода (отрицательный электрод), катода (положительный электрод) и электролита (среда, проводящая электрический заряд).', show_alert=True)
 
@bot.message_handler(commands=['o_bymage'])
def send_bymaga(message):
    bot.reply_to(message, "Она разлагается до 2 лет.Её можно кидать в специальные контейнеры для переработки или же можно сделать поделки из нее")
    bot.reply_to(message, "https://youtu.be/hATgu4lRq7w?si=_OeEUGMyvvvCCvxO")
    bot.reply_to(message, "https://youtu.be/x6_Re7eEJ1s?si=ciqC98OIkBhJWWUf")
@bot.message_handler(commands=['o_plastyke'])
def send_plastyke(message):
    bot.reply_to(message, "Основу большинства современных пластиков составляют органические полимеры, получаемые из нефтепродуктов. Он разлагается от нескольких десятилетий до 1000 лет и более, в зависимости от его типа. Его можно выкидывать в специальные контейнеры для перерабокти или сделать что то из них")
    bot.reply_to(message, "https://youtu.be/O9n7GnpkkWE?si=g1MzULMdwpNnAhZd")
    bot.reply_to(message, "https://youtu.be/IlZRhp881rw?si=lBPxz-mAsEle-ePx")
@bot.message_handler(commands=['o_batareykax'])
def send_batareyki(message):
    bot.reply_to(message, "Батарейки разлагаются более 100 лет, а некоторые источники указывают на срок до 200 лет. Его можно выкидывать в специальные контейнеры для перерабокти или провести эксперименты")
    bot.reply_to(message, "https://youtube.com/shorts/I5J_n1pitSM?si=LIN6_N-L2vqLr76i")
    bot.reply_to(message, "https://youtube.com/shorts/CXEhdHBMfhk?si=TAcqRBBoPkhWs655")

@bot.message_handler(commands=["opros"])
def create_poll(message):
    bot.send_message(message.chat.id, "тестик по пофоду мусора")
    answer_options = ["5 лет", "2 года", "10 лет"]

    bot.send_poll(
        chat_id=message.chat.id,
        question="сколько разлагается бумага",
        options=answer_options,
        type="quiz",
        correct_option_id=1,
        is_anonymous=False,
    )
    answer_options = ["состоит из искусственного полимера","состоит из дерева"]

    bot.send_poll(
        chat_id=message.chat.id,
        question="Из чего состоит пластик",
        options=answer_options,
        type="quiz",
        correct_option_id=0,
        is_anonymous=False,
    )
    answer_options = ["от 100 до 200 лет", "от 10 до 15 лет","от 500 до 1000 лет"]

    bot.send_poll(
        chat_id=message.chat.id,
        question="сколько разлагаются батарейки?",
        options=answer_options,
        type="quiz",
        correct_option_id=0,
        is_anonymous=False,
    )

bot.polling()
