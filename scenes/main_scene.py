import pygame
from ui.button import Button
from ui.container import UIContainer

class MainScene:
    def __init__(self):
        pass

        self.ui = UIContainer()

        start_button = Button(
            400, 250, 
            70, 50, 
            "Start", 
            lambda: self.game.change_scene("roster")
            )

        self.ui.add(start_button)

    def handle_events(self, events): #Does the action/lambda
        self.ui.handle_events(events)

    def draw(self, screen):
        screen.fill((30, 30, 30))
        self.ui.draw(screen)

