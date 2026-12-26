import pygame

from ui.container import UIContainer
from ui.button import Button
from ui.text import Text

class HomeScene:
    def __init__(self, game_state, season):
        self.game_state = game_state
        self.season = season
        self.ui = UIContainer()
        self.ui_elements = []

        self.popularity_bar_background = pygame.image.load("assets/images/Loading Bar Background.png")
        self.popularity_bar_image = pygame.image.load("assets/images/Loading Bar.png")

        self.popularity_bar_background = pygame.transform.scale(self.popularity_bar_background, (500, 100))
        self.popularity_bar_image = pygame.transform.scale(self.popularity_bar_image, (20, 100))

        #Text
        self.title = Text(
            480, 50, 
            "Tennis Sim IRL", 
            50, True
        )

        self.popularity_text = Text(
            200, 180, 
            "School Popularity", 
            20, False
        )

        self.morale_text = Text(
            200, 400,
            f"Morale: {self.game_state.morale}",
            20, False
        )

        self.coin_text = Text(
            200, 350,
            f"Coins: {self.game_state.coins}",
            20, False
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
            self.play_button,
            self.morale_text,
            self.coin_text
        ])

    def draw_popularity_bar(self, screen):
        screen.blit(self.popularity_bar_background, (50, 200))

        popularity = max(0, min(100, self.game_state.popularity))
        width = int(470 * (popularity / 100))

        bar = pygame.transform.scale(
            self.popularity_bar_image, (width, 100)
        )

        screen.blit(bar, (65, 200))
        Text(550, 170, f"{popularity}%", 24, True).draw(screen)

    def draw_standings(self, screen):
        Text(755, 125, "Standings", 28, True).draw(screen)
        Text(675, 160, "Team", 18, True).draw(screen)
        Text(845, 160, "W-L", 18, True).draw(screen)
        for index, row in enumerate(self.season.get_standings()):
            y = 188 + index * 26
            team_color = (255, 255, 255)
            if row["team"] == self.season.team_name:
                team_color = (255, 230, 120)
            Text(675, y, row["team"], 16, False, team_color).draw(screen)
            Text(845, y, f"{row['wins']}-{row['losses']}", 16, True, team_color).draw(screen)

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
            if self.play_button.check_click(event) and self.season.phase != "postseason":
                return "before_event"
            if self.team_button.check_click(event):
                return "team"
            if self.schedule_button.check_click(event):
                return "schedule"

        return None

    def update(self, screen, events):     
        new_scene = self.handle_events(events)

        if self.season.phase == "postseason":
            self.play_button.text = "Season Done"
            self.play_button.color = (90, 90, 90)
        else:
            self.play_button.text = "Play Next!"
            self.play_button.color = (52, 186, 235)
        self.play_button.text_surface = self.play_button.font.render(
            self.play_button.text, True, (255, 255, 255)
        )
        self.play_button.text_surface_rect = self.play_button.text_surface.get_rect(
            center=self.play_button.rect.center
        )

        screen.fill((36, 206, 212))

        self.ui.draw(screen, self.ui_elements)
        self.draw_popularity_bar(screen)
        self.draw_standings(screen)

        return new_scene
