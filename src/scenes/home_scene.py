import pygame

from ui.container import UIContainer
from ui.button import Button
from ui.text import Text

class HomeScene:
    def __init__(self, game_state):
        self.game_state = game_state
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

        popularity = max(0, min(100, self.game_state.popularity))
        width = int(470 * (popularity / 100))

        bar = pygame.transform.scale(
            self.popularity_bar_image, (width, 100)
        )

        screen.blit(bar, (65, 200))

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

    def detect_team(self, events):
        for event in events:
            click = self.team_button.check_click(event)

            if click:
                return "team"
        return None

    def handle_events(self, events):
        for event in events:
            if self.back_button.check_click(event):
                return "main"
            if self.play_button.check_click(event):
                return "before_event"
            if self.team_button.check_click(event):
                return "team"

        return None

    def update(self, screen, events):     
        new_scene = self.handle_events(events)

        screen.fill((36, 206, 212))

        self.ui.draw(screen, self.ui_elements)
        self.popularity_bar(screen)

        return new_scene
