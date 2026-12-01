import pygame

from ui.container import UIContainer
from ui.button import Button
from ui.text import Text

class HomeScene:
    def __init__(self):
        self.ui = UIContainer()
        self.ui_elements = []

        self.popularity_bar_background = pygame.image.load("assets/Loading Bar Background.png")
        self.popularity_bar_image = pygame.image.load("assets/Loading Bar.png")

        self.popularity_bar_background = pygame.transform.scale(self.popularity_bar_background, (500, 100))
        self.popularity_bar_image = pygame.transform.scale(self.popularity_bar_image, (20, 100))

        #Text
        self.title = Text(
            45, 50, 
            "Tennis Sim IRL", 
            50, True
        )

        self.popularity_text = Text(
            200, 180, "School Popularity", 20, False
        )

        #Buttons

        self.back_button = Button(
            50, 50, 100, 100, "Back"
        )

        self.team_button = Button(
            50, 430, 130, 80, "Team", font_size=40
        )
        self.schedule_button = Button(
            215, 430, 150, 80, "Schedule", font_size=35
        )
        self.play_button = Button(
            400, 430, 170, 80, "Play Next!", font_size=35
        )

        self.ui_elements.extend([
            self.title, 
            self.back_button,
            self.popularity_text,
            self.team_button,
            self.schedule_button,
            self.play_button
        ])

    def popularity_bar(self, screen):
        screen.blit(self.popularity_bar_background, (50, 200))
        screen.blit(self.popularity_bar_image, (65, 200))

    def detect_back(self, events):
        for event in events:
            click = self.back_button.check_click(event)
            if click:
                return "main"

        return None

    def detect_play(self, events):
        for event in events:
            click = self.play_button.check_click(event)
            if click:
                return "play"
        return None
    

    def update(self, screen, events):     
        new_scene = self.detect_back(events)
        if new_scene == None:
            new_scene = self.detect_play(events)

        screen.fill((36, 206, 212))

        self.ui.draw(screen, self.ui_elements)
        self.popularity_bar(screen)

        return new_scene