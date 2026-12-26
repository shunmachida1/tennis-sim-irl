import random

from ui.button import Button
from ui.container import UIContainer
from ui.text import Text


class PlayScene:
    def __init__(self, game_state, season):
        self.game_state = game_state
        self.season = season
        self.ui = UIContainer()
        self.back_button = Button(50, 50, 100, 70, "Back")
        self.win_button = Button(300, 360, 150, 90, "Win", font_size=36)
        self.loss_button = Button(510, 360, 150, 90, "Loss", font_size=36)
        self.result_text = None
        self.opponent = ""

    def begin_match(self, opponent=None):
        self.opponent = opponent or "your opponent"
        self.result_text = None

    def update_player_records(self, won):
        result = "wins" if won else "losses"
        for squad in ("varsity", "junior varsity"):
            for player in self.game_state.roster.get(squad, []):
                player["record"][result] += 1

    def update(self, screen, events):
        screen.fill((36, 206, 212))
        Text(480, 100, f"Kearney vs. {self.opponent}", 38, True).draw(screen)
        Text(480, 170, "How did the team do?", 24, True).draw(screen)
        self.ui.draw(screen, [self.back_button, self.win_button, self.loss_button])

        for event in events:
            if self.back_button.check_click(event):
                return "home"
            if self.win_button.check_click(event): # Win button pressed
                self.season.record_result(True)
                self.update_player_records(True)
                self.game_state.popularity = min(100, self.game_state.popularity + random.randint(10, 20))
                
                self.game_state.morale += random.randint(10, 30)
                if self.game_state.morale >= 100:
                    self.game_state.morale = 100
                self.result_text = "Victory! The team is celebrating."
                return "after_event"
            if self.loss_button.check_click(event): # Loss button pressed
                self.season.record_result(False)
                self.update_player_records(False)
                self.game_state.popularity = max(0, self.game_state.popularity - random.randint(5, 15))
                self.game_state.morale -= random.randint(10, 30)
                self.result_text = "A tough loss. The team heads back to school."
                return "after_event"
        return None
