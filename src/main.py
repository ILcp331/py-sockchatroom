import pygame as pg

from .config import FPS, WIDTH, HEIGHT
from .scenes.homescene import HomeScene

pg.init()


class App:
    def __init__(self):
        self.window = pg.display.set_mode((WIDTH, HEIGHT))
        self.clock = pg.time.Clock()

        pg.display.set_caption('Python Socket Chatroom')

        self.active_scene = HomeScene(self.window)

    def mainloop(self):
        while self.active_scene is not None:
            events = pg.event.get()

            self.active_scene.main(events)
            self.active_scene = self.active_scene.next_scene

            pg.display.update()
            self.clock.tick(FPS)
