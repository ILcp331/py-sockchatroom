import pygame as pg

from .scene import Scene
from .clientscene import ClientScene

pg.init()


class HomeScene(Scene):
    BG_COLOR = (0, 0, 0)

    def __init__(self, window):
        super().__init__(window)

    def process_event(self, event):
        if event.type == pg.KEYDOWN:
            if event.key == pg.K_RETURN:
                self.switch_to_scene(ClientScene(self.window))

    def update(self):
        pass

    def draw(self):
        self.window.fill(self.BG_COLOR)
