from random import randint
import requests
from datetime import datetime, timedelta

class Pokemon:
    pokemons = {}
    # Инициализация объекта (конструктор)
    def __init__(self, pokemon_trainer):
        self.pokemon_trainer = pokemon_trainer   
        self.pokemon_number = randint(1,1000)
        self.img = self.get_img()
        self.name = self.get_name()
        Pokemon.pokemons[pokemon_trainer] = self

    # Метод для получения картинки покемона через API
    def get_img(self):
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return (data['sprites']['other']['official-artwork']['front_default'])
        else:
            return "https://tr.pinterest.com/penajessica4/pokemon/"
    # Метод для получения имени покемона через API
    def get_name(self):
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return (data['forms'][0]['name'])
        else:
            return "Pikachu"

    # Метод класса для получения информации
    def info(self):
        return f"Имя твоего покемона: {self.name}"

    # Метод класса для получения картинки покемона
    def show_img(self):
        return self.img
    
class Wizard(Pokemon):
    
   if isinstance(Wizard): # Проверка на то, что enemy является типом данных Wizard (является экземпляром класса Волшебник)
    Wizard = Wizard
    random_number = (1,5)
    chance = random_number(1,5)
    if chance == 1:
        print("Покемон-волшебник применил щит в сражении")

    if Wizard.hp <10 >0:
        Wizard.hp += 20
        print("Вы восстанавили своего покемона")
    else:
        print("Вы не восстанавали своего покемона. Это может быть ошибка или у него(покемона) нужно восстанавить менее 20 хп")
    pass

class Fighter(Pokemon):
     Fighter = Fighter
     if Fighter.hp <10 >0:
        Fighter.hp += 20
        print("Вы восстанавили своего покемона")
     else:
        print("Вы не восстанавили своего покемона. Это может быть ошибка или у него(покемона) нужно восстанавить менее 20 хп")

     def attack(self, enemy):
        if enemy.hp > self.power:
            enemy.hp -= self.power
            return f"Сражение @{self.pokemon_trainer} с @{enemy.pokemon_trainer}"
        else:
            enemy.hp = 0
        return f"Победа @{self.pokemon_trainer} над @{enemy.pokemon_trainer}!"
     pass