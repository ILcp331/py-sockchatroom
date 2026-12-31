from abc import ABC, abstractmethod

import pygame as pg

pg.init()


class Scene(ABC):
    def __init__(self, window: pg.Surface):
        super().__init__()

        self.window = window
        self.next_scene = self

    @abstractmethod
    def process_event(self, event: pg.Event):
        pass

    @abstractmethod
    def update(self):
        pass

    @abstractmethod
    def draw(self):
        pass

    def main(self, events: list[pg.Event]):
        for event in events:
            if event.type == pg.QUIT:
                self.terminate()
                continue

            self.process_event(event)

        self.update()
        self.draw()

    def switch_to_scene(self, scene: Scene):
        self.next_scene = scene

    def terminate(self):
        self.next_scene = None
