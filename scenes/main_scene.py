import pygame
from ui.button import Button
from ui.container import UIContainer

class MainScene:
    def __init__(self):
        self.ui = UIContainer()
        self.scene = "main"

        self.buttons = []

        self.background = pygame.image.load("assets/main_scene_background.jpg").convert_alpha()
        self.background = pygame.transform.scale(self.background, (960, 540))


        self.start_button = Button(
            400, 250, 
            70, 50, 
            "Start", 
            )

        self.buttons.append(self.start_button)

    def detect_home(self, events):
        for event in events:
            click = self.start_button.check_click(event)
            if click:
                return "home"

    def update(self, screen, events):
        new_scene = self.detect_home(events)

        screen.blit(self.background, (0, 0))
        self.ui.draw(screen, self.buttons)

        return new_scene

