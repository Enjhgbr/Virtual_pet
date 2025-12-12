import json
import random
from json.encoder import ESCAPE
from operator import index

import pygame as pg



# Инициализация pg
pg.init()

# Размеры окна
SCREEN_WIDTH = 900
SCREEN_HEIGHT = 550

ICON_SIZE = 80
PADDING = 5
DOG_WIDTH = 310
DOG_HEIGHT = 500
DOG_Y = 170
BUTTON_WIGHT = 200
BUTTON_HEIGHT = 60
MENU_NAV_XPAD = 90
MENU_NAV_YPAD = 130
FOOD_SIZE = 200
TOY_SIZE = 100

font = pg.font.Font(None, 40)
mini_font = pg.font.Font(None, 15)
maxi_font = pg.font.Font(None, 200)


def load_image(file, width, height):
    image = pg.image.load(file).convert_alpha()
    image = pg.transform.scale(image, (width, height))
    return image


def text_render(text):
    return font.render(str(text), True, "black")


class Button:
    def __init__(self, text, x, y, width=BUTTON_WIGHT, height=BUTTON_HEIGHT, text_font=font, func=None):
        self.idle_image = load_image("../images/button.png", width, height)
        self.pressed_image = load_image("../images/button_clicked.png", width, height)
        self.image = self.idle_image
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)

        self.text_font = text_font

        self.text = self.text_font.render(str(text), True, "black")
        self.text_rect = self.text.get_rect()
        self.text_rect.center = self.rect.center

        self.is_pressed = False

        self.func = func

    def draw(self, screen):
        screen.blit(self.image, self.rect)
        screen.blit(self.image, self.rect)
        screen.blit(self.text, self.text_rect)

    def update(self):
        mouse_pos = pg.mouse.get_pos()
        if self.rect.collidepoint(mouse_pos):
            if self.is_pressed:
                self.image = self.pressed_image
            else:
                self.image = self.idle_image

    def is_clicked(self, event):
        if event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                self.is_pressed = True
                self.func()
        elif event.type == pg.MOUSEBUTTONUP and event.button == 1:
            self.is_pressed = False


class Item:
    def __init__(self, name, price, file, is_bought, is_using):
        self.name = name
        self.price = price
        self.file = file
        self.is_bought = is_bought
        self.is_using = is_using

        self.image = load_image(file, DOG_WIDTH // 1.7, DOG_HEIGHT // 1.7)
        self.full_image = load_image(file, DOG_WIDTH, DOG_HEIGHT)


class ClothesMenu:
    def __init__(self, game, data):
        self.game = game
        self.menu_page = load_image("../images/menu/menu_page.png", SCREEN_WIDTH, SCREEN_HEIGHT)
        print(data)
        self.bottom_label_off = load_image("../images/menu/bottom_label_off.png", SCREEN_WIDTH, SCREEN_HEIGHT)
        self.bottom_label_on = load_image("../images/menu/bottom_label_on.png", SCREEN_WIDTH, SCREEN_HEIGHT)
        self.top_label_off = load_image("../images/menu/top_label_off.png", SCREEN_WIDTH, SCREEN_HEIGHT)
        self.top_label_on = load_image("../images/menu/top_label_on.png", SCREEN_WIDTH, SCREEN_HEIGHT)

        self.items = []

        for item in data:
            self.items.append(Item(*item.values()))

        self.current_item = 0

        self.item_rect = self.items[0].image.get_rect()
        self.item_rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)

        self.next_button = Button("Вперёд", SCREEN_WIDTH - MENU_NAV_XPAD - BUTTON_WIGHT, SCREEN_HEIGHT - MENU_NAV_YPAD,
                                  width=int(BUTTON_WIGHT // 1.2), height=int(BUTTON_HEIGHT // 1.2),
                                  func=self.to_next)

        self.bought_or_no = "Куплено"
        self.using_or_no = "Надето"
        self.go_back = "Назад"
        self.use = "Надеть"
        self.buy = "Купить"
        self.clothes_name = self.items[0].name
        self.cost = self.items[0].price
        self.go_back_button = Button(self.go_back, SCREEN_WIDTH - 780, SCREEN_HEIGHT - 140, func=self.to_previous)
        self.buy_item = Button(self.buy, SCREEN_WIDTH - 550, SCREEN_HEIGHT - 185, func=self.buy_clothes)
        self.use_clothes = Button(self.use, SCREEN_WIDTH - 780, SCREEN_HEIGHT - 205, func=self.use_item)

    def to_next(self):
        if self.current_item != len(self.items) - 1:
            self.current_item += 1
            self.clothes_name = self.items[self.current_item].name
            self.cost = self.items[self.current_item].price

    def to_previous(self):
        if self.current_item != 0:
            self.current_item -= 1
            self.clothes_name = self.items[self.current_item].name
            self.cost = self.items[self.current_item].price



    def update(self):
        self.next_button.update()
        self.go_back_button.update()
        self.use_clothes.update()
        self.buy_item.update()

    def is_clicked(self, event):
        self.next_button.is_clicked(event)
        self.go_back_button.is_clicked(event)
        self.use_clothes.is_clicked(event)
        self.buy_item.is_clicked(event)

    def use_item(self):
        print(self.items[self.current_item].is_using)
        if self.items[self.current_item].is_bought == True:
            self.items[self.current_item].is_using = not self.items[self.current_item].is_using

    def buy_clothes(self):
        if self.game.money >= self.items[self.current_item].price:
            self.game.money -= self.items[self.current_item].price
            self.items[self.current_item].is_bought = not self.items[self.current_item].is_bought

    def draw(self, screen):
        screen.blit(self.menu_page, (0, 0))

        screen.blit(self.items[self.current_item].image, self.item_rect)

        if self.items[self.current_item].is_bought:
            screen.blit(self.bottom_label_on, (0, 0))
        else:
            screen.blit(self.bottom_label_off, (0, 0))
        if self.items[self.current_item].is_using:
            screen.blit(self.top_label_on, (0, 0))
        else:
            screen.blit(self.top_label_off, (0, 0))

        self.next_button.draw(screen)

        screen.blit(text_render(self.bought_or_no), (SCREEN_WIDTH - 255, SCREEN_HEIGHT - 365))
        screen.blit(text_render(self.using_or_no), (SCREEN_WIDTH - 250, SCREEN_HEIGHT - 433))
        self.go_back_button.draw(screen)
        self.use_clothes.draw(screen)
        self.buy_item.draw(screen)
        screen.blit(text_render(self.cost), (SCREEN_WIDTH - 463, SCREEN_HEIGHT - 385))
        screen.blit(text_render(self.clothes_name), (SCREEN_WIDTH // 2.5, SCREEN_HEIGHT - 450))


class Food:
    def __init__(self, name, price, file, satiety, medicine_power=0):
        self.name = name
        self.price = price
        self.satiety = satiety
        self.medicine_power = medicine_power
        self.image = load_image(file, FOOD_SIZE, FOOD_SIZE)


class FoodMenu:
    def __init__(self, game):
        self.game = game
        self.menu_page = load_image("../images/menu/menu_page.png", SCREEN_WIDTH, SCREEN_HEIGHT)

        self.bottom_label_off = load_image("../images/menu/bottom_label_off.png", SCREEN_WIDTH, SCREEN_HEIGHT)
        self.bottom_label_on = load_image("../images/menu/bottom_label_on.png", SCREEN_WIDTH, SCREEN_HEIGHT)
        self.top_label_off = load_image("../images/menu/top_label_off.png", SCREEN_WIDTH, SCREEN_HEIGHT)
        self.top_label_on = load_image("../images/menu/top_label_on.png", SCREEN_WIDTH, SCREEN_HEIGHT)

        self.items = [Food("Мясо", 30, "../images/food/meat.png", 10),
                      Food("Корм", 40, "../images/food/dog food.png", 15),
                      Food("Элитный корм", 100, "../images/food/dog food elite.png", 25, medicine_power=2),
                      Food("Лекарство", 200, "../images/food/medicine.png", 0, medicine_power=10)]

        self.current_item = 0

        self.item_rect = self.items[0].image.get_rect()
        self.item_rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)

        self.next_button = Button("Вперёд", SCREEN_WIDTH - MENU_NAV_XPAD - BUTTON_WIGHT, SCREEN_HEIGHT - MENU_NAV_YPAD,
                                  width=int(BUTTON_WIGHT // 1.2), height=int(BUTTON_HEIGHT // 1.2),
                                  func=self.to_next)

        self.go_back = "Назад"
        self.eat = "Съесть"
        self.cost = self.items[0].price
        self.food_name = self.items[0].name
        self.go_back_button = Button(self.go_back, SCREEN_WIDTH - 780, SCREEN_HEIGHT - 140, func=self.to_previous)
        self.eat_button = Button(self.eat, SCREEN_WIDTH - 550, SCREEN_HEIGHT - 185, func=self.use_food)

    def food_menu_on(self):
        self.mode = "Food menu"

    def to_next(self):
        if self.current_item != len(self.items) - 1:
            self.current_item += 1
            self.cost = self.items[self.current_item].price
            self.food_name = self.items[self.current_item].name

    def to_previous(self):
        if self.current_item != 0:
            self.current_item -= 1
            self.cost = self.items[self.current_item].price
            self.food_name = self.items[self.current_item].name

    def update(self):
        self.next_button.update()
        self.go_back_button.update()
        self.eat_button.update()

    def is_clicked(self, event):
        self.next_button.is_clicked(event)
        self.go_back_button.is_clicked(event)
        self.eat_button.is_clicked(event)

    def use_food(self):
        if self.game.money >= self.items[self.current_item].price:
            self.game.money -= self.items[self.current_item].price
            self.game.satiety += self.items[self.current_item].satiety
            self.game.health += self.items[self.current_item].medicine_power


    def draw(self, screen):

        screen.blit(self.menu_page, (0, 0))

        screen.blit(self.items[self.current_item].image, self.item_rect)

        self.next_button.draw(screen)
        self.go_back_button.draw(screen)
        screen.blit(text_render(self.cost), (SCREEN_WIDTH - 463, SCREEN_HEIGHT - 385))
        if len(self.food_name) <= 4:
            screen.blit(text_render(self.food_name), (SCREEN_WIDTH - 500, SCREEN_HEIGHT - 450))
        else:
            screen.blit(text_render(self.food_name), (SCREEN_WIDTH - 540, SCREEN_HEIGHT - 450))
        self.eat_button.draw(screen)


class Toy(pg.sprite.Sprite):
    def __init__(self):
        pg.sprite.Sprite.__init__(self)
        rand_file = random.choice(["images/toys/ball.png", "images/toys/blue bone.png", "images/toys/red bone.png"])
        self.image = load_image(rand_file, TOY_SIZE, TOY_SIZE)
        self.rect = self.image.get_rect()
        self.rect.center = (random.randint(200, 700), SCREEN_HEIGHT // 3)


    def draw(self, screen):
        screen.blit(self.image, self.rect)

    def update(self):
        self.rect.y += 1


class Dog(pg.sprite.Sprite):
    def __init__(self):
        pg.sprite.Sprite.__init__(self)
        self.mini_dog = load_image("../images/dog.png", DOG_WIDTH // 2, DOG_HEIGHT // 2)
        self.rect = self.mini_dog.get_rect()
        self.rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 1.35)

    def update(self):
        keys = pg.key.get_pressed()

        if keys[pg.K_a]:
            self.rect.x -= 1
        if keys[pg.K_d]:
            self.rect.x += 1


class MiniGame:
    def __init__(self, game):
        self.game = game

        self.background = load_image("../images/game_background.png", SCREEN_WIDTH, SCREEN_HEIGHT)



        self.dog = Dog()
        self.toys = pg.sprite.Group()
        #self.toy = Toy()

        self.score = 0

        self.start_time = pg.time.get_ticks()
        self.interval = 1000 * 5

    def new_game(self):
        self.dog = Dog()
        self.toys = pg.sprite.Group()

        self.score = 0

        self.start_time = pg.time.get_ticks()
        self.interval = 1000 * 5

    def update(self):
        self.dog.update()
        self.toys.update()
        if random.randint(0, 100) == 0:
            self.toys.add(Toy())
        hits = pg.sprite.spritecollide(self.dog, self.toys, True, pg.sprite.collide_rect_ratio(0.6))
        self.score += len(hits)
        if pg.time.get_ticks() - self.start_time > self.interval:
            self.game.happiness += int(self.score)
            self.game.mode = "Main"
            self.score = 0

    def draw(self, screen):
        screen.blit(self.background, (0, 0))

        # screen.blit(self.dog.image, self.dog.rect)

        screen.blit(text_render(self.score), (MENU_NAV_XPAD + 20, 80))

        self.toys.draw(screen)

        screen.blit(self.dog.mini_dog, self.dog.rect)
        #self.toy.draw(screen)


class Game:
    def __init__(self):

        # Создание окна
        self.screen = pg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pg.display.set_caption("Виртуальный питомец")

        with open("save.json", encoding="utf-8") as f:
            data = json.load(f)

        self.happiness = data["happieness"]
        self.satiety = data["satiety"]
        self.health = data["health"]
        self.money = data["money"]
        self.food = "Еда"
        self.clothes = "Одежда"
        self.mini_games = "Игры"

        self.background = load_image("../images/background.png", SCREEN_WIDTH, SCREEN_HEIGHT)

        self.happiness_image = load_image("../images/happiness.png", ICON_SIZE, ICON_SIZE)

        self.satiety_image = load_image("../images/satiety.png", ICON_SIZE, ICON_SIZE)

        self.health_image = load_image("../images/health.png", ICON_SIZE, ICON_SIZE)

        self.money_image = load_image("../images/money.png", ICON_SIZE, ICON_SIZE)

        self.dog_image = load_image("../images/dog.png", DOG_WIDTH, DOG_HEIGHT)

        button_x = SCREEN_WIDTH - BUTTON_WIGHT - PADDING

        self.eat_button = Button(self.food, button_x, PADDING + ICON_SIZE, func=self.food_menu_on)
        self.clothes_button = Button(self.clothes, button_x, PADDING + ICON_SIZE + PADDING + ICON_SIZE,
                                     func=self.clothes_menu_on)
        self.games_button = Button(self.mini_games, button_x, ICON_SIZE * 3 + PADDING * 3, func=self.game_on)

        self.upgrade_button = Button("Улучшить", SCREEN_WIDTH - ICON_SIZE, 0,
                                     width=BUTTON_WIGHT // 3, height=BUTTON_HEIGHT // 3,
                                     text_font=mini_font, func=self.increase_money)

        self.clothes_menu = ClothesMenu(self, data["clothes"])
        self.food_menu = FoodMenu(self)

        self.INCREASE_COINS = pg.USEREVENT + 1
        self.DECREASE = pg.USEREVENT + 2
        pg.time.set_timer(self.INCREASE_COINS, 1000)
        pg.time.set_timer(self.DECREASE, 1000)

        self.cost_of_upgrade = {}

        for key, value in data["cost_of_upgrades"].items():
            self.cost_of_upgrade[int(key)] = value

        self.coin_per_second = data["coins_per_second"]

        self.mode = "Main"

        self.mini_game = MiniGame(self)

        self.run()

    def clothes_menu_on(self):
        self.mode = "Clothes menu"

    def food_menu_on(self):
        self.mode = "Food menu"

    def game_on(self):
        self.mode = "Mini game"
        self.mini_game.new_game()

    def run(self):
        while True:
            self.event()
            self.update()
            self.draw()

    def increase_money(self):
        for key, val in self.cost_of_upgrade.items():
            if val == False and self.money >= key:
                self.money -= key
                self.cost_of_upgrade[key] = True

                self.coin_per_second += 1

    def event(self):
        for event in pg.event.get():
            if event.type == pg.QUIT:
                if self.mode == "Game over":
                    data = {
                        "happieness": 100,
                        "satiety": 100,
                        "health": 100,
                        "money": 10,
                        "coins_per_second": 1,
                        "cost_of_upgrades": {
                            "100": False,
                            "1000": False,
                            "5000": False,
                            "10000": False
                        },
                        "clothes": [
                            {
                                "name": "Синяя футболка",
                                "price": 10,
                                "image": "images/items/blue t-shirt.png",
                                "is_using": False,
                                "is_bought": False
                            },
                            {
                                "name": "Ботинки",
                                "price": 50,
                                "image": "images/items/boots.png",
                                "is_using": False,
                                "is_bought": False
                            },
                            {
                                "name": "Шляпа",
                                "price": 50,
                                "image": "images/items/hat.png",
                                "is_using": False,
                                "is_bought": False
                            }
                        ]
                    }

                else:
                    data = {
                        "happieness": self.happiness,
                        "satiety": self.satiety,
                        "health": self.health,
                        "money": self.money,
                        "coins_per_second": self.coin_per_second,
                        "cost_of_upgrades": {
                            "100": self.cost_of_upgrade[100],
                            "1000": self.cost_of_upgrade[1000],
                            "5000": self.cost_of_upgrade[5000],
                            "10000": self.cost_of_upgrade[10000]
                        },

                        "clothes": []
                    }

                for item in self.clothes_menu.items:
                    data["clothes"].append({"name": item.name,
                                            "price": item.price,
                                            "image": item.file,
                                            "is_using": item.is_using,
                                            "is_bought": item.is_bought})

                with open("save.json", "w", encoding="utf-8") as f:
                    json.dump(data, f, ensure_ascii=False)

                pg.quit()
                exit()

            if event.type == pg.KEYDOWN:
                if event.key == pg.K_ESCAPE:
                    self.mode = "Main"

            if event.type == self.INCREASE_COINS:
                self.money += self.coin_per_second

            if event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
                self.money += self.coin_per_second

            self.eat_button.is_clicked(event)
            self.clothes_button.is_clicked(event)
            self.games_button.is_clicked(event)
            self.upgrade_button.is_clicked(event)

            if self.mode == "Clothes menu":
                self.clothes_menu.is_clicked(event)
            if self.mode == "Food menu":
                self.food_menu.is_clicked(event)

            if event.type == self.DECREASE:
                chance = random.randint(1, 10)
                if chance <= 5:
                    self.satiety -= 1
                elif 5 < chance <= 9:
                    self.happiness -= 1
                else:
                    self.health -= 1

    def update(self):
        self.eat_button.update()
        self.clothes_button.update()
        self.games_button.update()
        self.upgrade_button.update()
        if self.mode == "Clothes menu":
            self.clothes_menu.update()
        if self.mode == "Food menu":
            self.food_menu.update()
        if self.mode == "Mini game":
            self.mini_game.update()

        if self.happiness <= 0 or self.satiety <= 0 or self.health <= 0:
            self.mode = "Game over"

    def draw(self):
        pg.display.flip()

        self.screen.blit(self.background, (0, 0))
        self.screen.blit(self.happiness_image, (PADDING, PADDING))
        self.screen.blit(self.satiety_image, (PADDING, PADDING * 2 + ICON_SIZE))
        self.screen.blit(self.health_image, (PADDING, PADDING * 3 + ICON_SIZE * 2))
        self.screen.blit(self.dog_image, (SCREEN_WIDTH // 2 - DOG_WIDTH // 2, SCREEN_HEIGHT // 2 - DOG_Y))
        self.screen.blit(self.money_image, (SCREEN_WIDTH - PADDING - ICON_SIZE, PADDING))
        self.screen.blit(text_render(self.happiness), (PADDING + ICON_SIZE, PADDING * 6))
        self.screen.blit(text_render(self.satiety), (PADDING + ICON_SIZE, PADDING * 7 + ICON_SIZE))
        self.screen.blit(text_render(self.health), (PADDING + ICON_SIZE, PADDING * 8 + ICON_SIZE + ICON_SIZE))
        self.screen.blit(text_render(self.money), (SCREEN_WIDTH - (PADDING * 6) - ICON_SIZE, PADDING * 6))

        self.eat_button.draw(self.screen)
        self.clothes_button.draw(self.screen)
        self.games_button.draw(self.screen)
        self.upgrade_button.draw(self.screen)

        for item in self.clothes_menu.items:
            if item.is_using:
                self.screen.blit(item.full_image, (SCREEN_WIDTH // 2 - DOG_WIDTH // 2, DOG_Y // 1.6))

        if self.mode == "Clothes menu":
            self.clothes_menu.draw(self.screen)

        elif self.mode == "Food menu":
            self.food_menu.draw(self.screen)

        elif self.mode == "Mini game":
            self.mini_game.draw(self.screen)

        elif self.mode == "Game over":
            text = maxi_font.render("ПРОИГРЫШ", True, "red")
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            self.screen.blit(text, text_rect)

if __name__ == "__main__":
    Game()
