import logging
import time
import math
from aiogram import Bot, Dispatcher, executor, types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


bot = Bot(token="тут_будет_ваш_токен")
dp = Dispatcher(bot)
klaviatura=ReplyKeyboardMarkup(resize_keyboard=True)
btn_credit_s_pogah=KeyboardButton("Кредитный калькулятор, сравнение досрочного погашения кредита и обычного")
btn_vcladi=KeyboardButton("Калькулятор вкладов")
btn_52=KeyboardButton("игра 52 недели")
btn_finanse=KeyboardButton("финансовая подушка безопасности")
btn_nazavis=KeyboardButton("счетчик финансовой независимости")

klaviatura.add(btn_credit_s_pogah).add(btn_vcladi).add(btn_52).add(btn_finanse).add(btn_nazavis)

@dp.message_handler(commands=['start'])
async def process_start_command(message: types.Message):
    await message.reply(" Привет я финансовый бот, выбери нужную тебе функцию и следуй указаниям введите сумму вклада", reply_markup=klaviatura)
@dp.message_handler(commands=['help'])
async def process_start_command(message: types.Message):
    await message.reply("Опишите вашу проблему")

@dp.message_handler(text="Кредитный калькулятор, сравнение досрочного погашения кредита и обычного")
async def process_start_command(message: types.Message):
    await message.reply("Ведите через пробел сначала сумму вашего кредите, потом срок в месяцах, годоввой процент и сумму которую вы готовы переплатить")
@dp.message_handler()
async def bez_dosrok(message: types.Message):
    data = message.text.split()
    if len(data) == 4:
        p = float(data[0])
        n = int(data[1])
        stavk = float(data[2])
        dosrok = float(data[3])
        i=stavk/100/12
        A = p * ((i * (1 + i) ** n) / ((1 + i) ** n - 1))
        As = p * ((i * (1 + i) ** n) / ((1 + i) ** n - 1))+dosrok
        B = A * n
        AS=((math.log(As))/(As-p*i))/math.log(1+i)
        AB=As*AS
        ecom=B-AB
        C = B - p
        AC=AB-p
        await message.answer(f"Ежемесячный платеж по вашему кредиту без внесения дополнительного платежа составит:{A}, с ним{As} ")
        await message.answer(f"Общая сумма выплат без внесения дополнительного платежа:{B}, с ним:{AB}")
        await message.answer(f"Переплата без внесения дополнительного платежа составит:{C}, с ним:{AC}")
        await message.answer(f"Экономия при внесении дополнительного ежемесячного платежа составит:{ecom}")
    else:
        await message.answer("Введите 4 числа через пробел (сумму, срок, процент, суму готовую переплачивать каждый месяц")



@dp.message_handler(text="Калькулятор вкладов")
async def process_start_command(message: types.Message):
    await message.reply("Ведите через пробел сначала сумму вашего кредите, потом годовой процент, и его срок")
@dp.message_handler()
async def process_start_command(message: types.Message):
    data = message.text.split()
    if len(data) == 3:
        p = float(data[0])
        n = int(data[2])
        stavk = float(data[1])
        i=stavk/100/12
        A=p*((1+i)**n)
        B=A-p
        await message.answer(f"Через {n} месяцев вы получите: {A} руб")
        await message.answer(f"Чистая прибыль сосатвит: {B}")
    else:
        await message.answer("Введите 3 числа через пробел (сумму, годовай процент, срок ")
@dp.message_handler(text="игра 52 недели")
async def process_start_command(message: types.Message):
    await message.reply("Ведите с какой суммы вы готовы начать")
@dp.message_handler()
async def calculate_wealth(message: types.Message):
    try:
        amount = float(message.text)
        result = amount * 52 + (52 * 51 / 2) * 50
        await message.answer(f"Если начнете с {amount} руб., накопите {result} руб.")
    except ValueError:
        await message.answer("Пожалуйста, введите число цифрами!")

@dp.message_handler(text="финансовая подушка безопасности")
async def process_start_command(message: types.Message):
    await message.reply("Ведите через пробел сначала сколько вы тратите в месяц, потом сколько месяцев вы хотите прожить без работы и ожидаемую инфляцию за год")
@dp.message_handler()
async def calculate_wealth(message: types.Message):
    data = message.text.split()
    if len(data)==3:
        p = float(data[0])
        n = int(data[1])
        s= float(data[2])
        A=p*n*(1+(s/100*12))
        await message.answer(f"Чтобы прожить {n} месяцов без дохода вам потребуется: {A} руб")
    else:
        await message.answer("Введите 3 числа через пробел (сумму, количество месяцев, процент инфляции за год ")

@dp.message_handler(text="счетчик финансовой независимости")
async def process_start_command(message: types.Message):
    await message.reply("Ведите сколько вы хотите получать в месяц не работая")
@dp.message_handler()
async def calculate_wealth(message: types.Message):
    data = message.text.split()
    if len(data)==1:
        p = float(data[0])
        A=p*12*25
        await message.answer(f"Чтобы получать {p} руб не работая вам потребуется накопить на вкладе превышающем годовую инфляцию: {A} руб")
    else:
        await message.answer("Введите числом")

if __name__ == '__main__':
    from aiogram import executor
    executor.start_polling(dp,skip_updates=True)