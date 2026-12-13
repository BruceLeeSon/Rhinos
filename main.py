import arcade
import math
import time

SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 700
SCREEN_TITLE = "KPop Demon Hunters"

class Rhino(arcade.Sprite):
    def __init__(self):
        super().__init__("images/green.png", 0.12)
        self.active = True

    def update(self):
        if self.active == True:

            # self.part_x =

            self.center_x += self.change_x
            self.center_y += self.change_y
            self.angle += self.change_angle


class Game(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        self.background = arcade.load_texture("images/background.png")
        self.green = Rhino()
        self.left_pressed = False
        self.right_pressed = False
        self.up_pressed = False
        self.down_pressed = False

    def setup(self):
        self.green.center_x = 90
        self.green.center_y = 190

    def update(self, delta_time: float):
        self.green.update()

    def on_draw(self):
        self.clear((255, 255, 255))
        arcade.draw_texture_rectangle(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, SCREEN_WIDTH, SCREEN_HEIGHT, self.background)
        self.green.draw()

    def on_key_press(self, symbol: int, modifiers: int):
        if symbol == arcade.key.LEFT:
            self.left_pressed = True
            self.right_pressed = False
            self.green.change_angle = 2.9

        if symbol == arcade.key.RIGHT:
            self.right_pressed = True
            self.left_pressed = False
            self.green.change_angle = -2.9

        if symbol == arcade.key.UP:
            self.up_pressed = True
            self.down_pressed = False

            self.green.change_x = 4
            self.green.change_y = 4

        if symbol == arcade.key.DOWN:
            self.up_pressed = False
            self.down_pressed = True
            self.green.change_x = -4
            self.green.change_y = -4


    def on_key_release(self, symbol: int, modifiers: int):
        if symbol == arcade.key.LEFT and not self.right_pressed:
            self.green.change_angle = 0
        if symbol == arcade.key.RIGHT and not self.left_pressed:
            self.green.change_angle = 0

        if symbol == arcade.key.UP and not self.down_pressed:
            self.green.change_x = 0
            self.green.change_y = 0

        if symbol == arcade.key.DOWN and not self.up_pressed:
            self.green.change_x = 0
            self.green.change_y = 0


window = Game(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
window.setup()

arcade.run()