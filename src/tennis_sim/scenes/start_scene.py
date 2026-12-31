import pygame
from tennis_sim.ui.button import Button
from tennis_sim.ui.text import Text
from tennis_sim.ui.container import UIContainer

class StartScene:
    def __init__(self):
        self.ui_container = UIContainer()
        self.scene = "main"

        self.ui = []

        self.background = pygame.image.load("assets/images/main_scene_background.jpg").convert_alpha()
        self.background = pygame.transform.scale(self.background, (960, 540))

        self.start_button = Button(
            400, 250, 
            70, 50, 
            "Play",
            )

        self.title = Text(
            480, 50, 
            "Tennis Sim IRL", 
            50, True)

        self.ui.extend([self.start_button, self.title])

    def detect_home(self, events):
        for event in events:
            click = self.start_button.check_click(event)
            if click:
                return "saves"
        return None

    def update(self, screen, events):
        new_scene = self.detect_home(events)

        screen.blit(self.background, (0, 0))
        self.ui_container.draw(screen, self.ui)

        return new_scene

