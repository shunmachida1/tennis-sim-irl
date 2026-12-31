import pygame

from tennis_sim.ui.button import Button
from tennis_sim.ui.container import UIContainer
from tennis_sim.ui.text import Text


class EventScene:
    def __init__(self, game_state, event_manager):
        self.game_state = game_state
        self.event_manager = event_manager
        self.ui = UIContainer()
        self.event = None
        self.timing = None
        self.return_scene = "home"
        self.choice_buttons = [
            Button(150, 330, 300, 90, "Choice 1", font_size=24),
            Button(510, 330, 300, 90, "Choice 2", font_size=24),
        ]

    def begin(self, timing, return_scene):
        self.timing = timing
        self.return_scene = return_scene
        self.event = self.event_manager.get_event(timing)

    def update(self, screen, events):
        screen.fill((26, 39, 64))
        if self.timing == "before":
            heading = "BEFORE THE MATCH"
        else:
            heading = "AFTER THE MATCH"
        Text(480, 55, heading, 24, True, (255, 210, 85)).draw(screen)
        Text(480, 115, self.event["name"], 38, True).draw(screen)
        Text(480, 175, self.event["description"], 22, True).draw(screen)

        for index, button in enumerate(self.choice_buttons):
            choice = self.event["choices"][index]
            button.text = choice["text"]
            button.text_surface = button.font.render(button.text, True, (255, 255, 255))
            button.text_surface_rect = button.text_surface.get_rect(center=button.rect.center)
            coin_change = choice["effect"].get("coins", 0)
            can_afford = coin_change >= 0 or self.game_state.coins >= -coin_change
            if can_afford:
                button.color = (52, 186, 235)
            else:
                button.color = (90, 90, 90)
            button.draw(screen)

        stats = f"Morale {self.game_state.morale}    Popularity {self.game_state.popularity}    Coins {self.game_state.coins}"
        Text(480, 255, stats, 22, True).draw(screen)

        for event in events:
            if event.type != pygame.MOUSEBUTTONDOWN or event.button != 1:
                continue
            for index, button in enumerate(self.choice_buttons):
                if button.rect.collidepoint(event.pos):
                    choice = self.event["choices"][index]
                    coin_change = choice["effect"].get("coins", 0)
                    if coin_change < 0 and self.game_state.coins < -coin_change:
                        continue
                    self.event_manager.apply_choice(self.game_state, self.event, index)
                    return self.return_scene

        return None
