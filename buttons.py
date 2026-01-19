
from telebot.types import ReplyKeyboardMarkup,KeyboardButton

uzbekistan_regions = [
    "Tashkent","Andijan","Bukhara","Fergana","Jizzakh","Kashkadarya","Navoiy","Namangan",
    "Samarkand","Sirdarya","Surkhandarya", "Karakalpakstan","Tashkent Region","Khorezm"
]

def vil_button():
    markup = ReplyKeyboardMarkup(resize_keyboard=True,row_width=3)
    button = []
    for i in uzbekistan_regions:
        button.append(KeyboardButton(i))
    markup.add(*button)
    return markup

regions = {
    "Fergana": ["Fergana", "Margilan", "Kokand", "Rishton", "Quvasoy", "Sokh", "Baghdad"],
    "Andijan": ["Andijan", "Asaka", "Shahrixan", "Kurgantepa"],
    "Namangan": ["Namangan", "Chust", "Pap"],
    "Samarkand": ["Samarkand", "Kattakurgan", "Urgut"],
    "Bukhara": ["Bukhara", "Gijduvan", "Kogon"],
    "Khorezm": ["Urgench", "Khiva"],
    "Karakalpakstan": ["Nukus", "Khujayli", "Takhiatash"],
}

def city_namee(region):
    markup = ReplyKeyboardMarkup(resize_keyboard=True,row_width=2)
    button = []
    for i in regions.get(region,[]):
        button.append(KeyboardButton(i))
    markup.add(*button)
    return markup

