import telebot
import webbrowser
import os
from dotenv import load_dotenv
from telebot import types

load_dotenv()

bot = telebot.TeleBot(os.getenv('ТОКЕН'))

@bot.message_handler(commands=['site', 'website'])
def site(message):
    webbrowser.open('https://www.youtube.com/@Idris-e9v')

@bot.message_handler(commands=['start', 'main', 'hello'])
def main(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton('Посмотреть расписание')
    btn2 = types.KeyboardButton('Спросить дз на завтра')
    markup.row(btn1, btn2)
    file = open('./skecher.jpg', 'rb')
    bot.send_photo(message.chat.id, file, reply_markup=markup )

    bot.send_message(
        message.chat.id,
        f'Привет, {message.from_user.first_name}!',
        reply_markup=markup
    )
    bot.register_next_step_handler(message, on_click)


def on_click(message):
    if message.text == 'Посмотреть расписание':
        bot.send_message(message.chat.id, 'Вот ваше расписание')
    elif message.text == 'Спросить дз на завтра':
        bot.send_message(message.chat.id, 'Вот дз на завтрашний день')




@bot.message_handler(commands=['help'])
def main(message):
    bot.send_message(message.chat.id, 'Полезные команды <u>/site</u>', parse_mode='html') 


@bot.message_handler()
def info(message):
    if  message.text.lower() == 'привет':
        bot.send_message(message.chat.id, f'Привет, {message.from_user.first_name} {message.from_user.last_name}')
    elif message.text.lower() == 'id':
        bot.reply_to(message, f'ID: {message.from_user.id}')  




bot.polling(none_stop=True)
