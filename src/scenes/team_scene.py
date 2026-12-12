import pygame

from ui.container import UIContainer
from ui.button import Button
from ui.text import Text

class TeamScene:
    def __init__(self):
        self.ui = UIContainer()
        self.ui_elements = []

        #Text
        self.title = Text(
            480, 50, 
            "Your Team", 
            50, True
        )

        #Buttons

        self.back_button = Button(
            50, 50, 100, 100, "Back"
        )

        self.ui_elements.extend([
            self.title, self.back_button
        ])

    def detect_back(self, events):
        for event in events:
            click = self.back_button.check_click(event)
            if click:
                return "home"

        return None

    def handle_events(self, events):
        for event in events:
            if self.back_button.check_click(event):
                return "home"
            
        return None
    

    def update(self, screen, events):     
        new_scene = self.handle_events(events)

        screen.fill((36, 206, 212))

        self.ui.draw(screen, self.ui_elements)

        return new_scene
