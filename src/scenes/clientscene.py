import pygame as pg

from .scene import Scene

pg.init()


class ClientScene(Scene):
    BG_COLOR = (16, 16, 64)

    def __init__(self, window):
        super().__init__(window)

    def process_event(self, event):
        pass

    def update(self):
        pass

    def draw(self):
        self.window.fill(self.BG_COLOR)
