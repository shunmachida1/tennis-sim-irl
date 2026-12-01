import pygame

from ui.button import Button
from ui.container import UIContainer

class PlayScene:
    def __init__(self):
        self.ui = UIContainer()
        self.ui_elements = []

        self.back_button = Button(
            50, 50, 100, 100, "Back"
        )
        self.win_button = Button(
            50, 430, 130, 80, "Win", font_size=40
        )
        self.loss_button = Button(
            215, 430, 150, 80, "Loss", font_size=35
        )
        self.ui_elements.extend([
            self.back_button,
            self.win_button,
            self.loss_button
        ])
    def detect_back(self, events):
        for event in events:
            click = self.back_button.check_click(event)
            if click:
                return "home"
        return "play"

    def update(self, screen, events):
        new_scene = self.detect_back(events)
        screen.fill((36, 206, 212))
        self.ui.draw(screen, self.ui_elements)
        return new_scene
