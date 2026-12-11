import pygame

from ui.button import Button
from ui.container import UIContainer
import random

class PlayScene:
    def __init__(self, game_state):
        self.game_state = game_state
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

    def detect_win(self, events):
        for event in events:
            click = self.win_button.check_click(event)
            if click:
                self.game_state.popularity += random.randint(10, 30)
                return True
                
        return False
    
    def detect_loss(self, events):
        for event in events:
            click = self.loss_button.check_click(event)
            if click:
                self.game_state.popularity -= random.randint(10, 30)
                return True
                
        return False

    def handle_events(self, events):
        for event in events:
            if self.back_button.check_click(event):
                return "main"
            if self.play_button.check_click(event):
                return "play"
            if self.team_button.check_click(event):
                return "team"

    def update(self, screen, events):
        new_scene = self.detect_back(events)

        win = self.detect_win(events)
        loss = self.detect_loss(events)

        if win:
            self.game_state.wins += 1
        if loss:
            self.game_state.losses += 1

        screen.fill((36, 206, 212))
        self.ui.draw(screen, self.ui_elements)
        return new_scene
