from telebot.async_telebot import AsyncTeleBot
from telebot.types import Message
from aiohttp import ClientSession
from buttons import vil_button,city_namee,regions
from TOKENAPI import TOKEN,API
import asyncio

bot = AsyncTeleBot(TOKEN)

@bot.message_handler(commands=['start'])
async def reaction_to_start(message: Message):
    chat_id = message.chat.id
    await bot.send_message(chat_id,"Viloyatingizni tanlang👇",reply_markup=vil_button())

@bot.message_handler(func=lambda m: m.text in regions)
async def region_handler(message: Message):
    chat_id = message.chat.id
    await bot.send_message(chat_id,f"{message.text} viloyati shaharlarini tanlang:",reply_markup=city_namee(message.text))

all_city = []
for cities in regions.values():  
    for city in cities:        
        all_city.append(city)   



async def get_weather(city_name):
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city_name,
        "appid": API,
        "units": "metric"
    }
    async with ClientSession() as res:
        async with res.get(url,params=params) as r:
            data = await r.json()
            temp = data["main"]["temp"]
            havo = data["weather"][0]["description"]
            return f"{city_name}🌡{temp} gradus C\n{havo}"
        
@bot.message_handler(func=lambda x: True)
async def return_weather(message: Message):
    chat_id = message.chat.id
    text = message.text.strip()

    if text in all_city:
        weather = await get_weather(text)
        await bot.send_message(chat_id, weather)
    else:
        await bot.send_message(chat_id,"❌ Bunday shahar yo'q.\nTugmalardan foydalaning 👇",reply_markup=vil_button())


async def main():
    print("BOT ISHLADI")
    await bot.infinity_polling()

if __name__ == "__main__":
    asyncio.run(main())