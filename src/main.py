import pygame as pg

from .config import FPS, WIDTH, HEIGHT

pg.init()


class App:
    def __init__(self):
        self.window = pg.display.set_mode((WIDTH, HEIGHT))
        self.clock = pg.time.Clock()

        pg.display.set_caption('Python Socket Chatroom')

        self.running = True

    def mainloop(self):
        while self.running:
            self.window.fill((0, 0, 0))

            for e in pg.event.get():
                if e.type == pg.QUIT:
                    self.running = False

            # Code here

            pg.display.update()
            self.clock.tick(FPS)
