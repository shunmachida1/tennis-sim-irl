import csv
import random

import pygame

from tennis_sim.ui.button import Button
from tennis_sim.ui.text import Text


class CoachSelectionScene:
    def __init__(self, game_state):
        self.game_state = game_state
        self.candidates = []
        self.reroll_cost = 3
        self.coach_names = self._load_names()
        self.coach_cards = [pygame.Rect(125, 155, 300, 190), pygame.Rect(535, 155, 300, 190)]
        self.reroll_button = Button(175, 430, 250, 60, "Reroll", font_size=23)
        self.lock_button = Button(535, 430, 250, 60, "Lock in Coaches", font_size=23)
        self.roll_candidates()

    @staticmethod
    def _load_names():
        with open("assets/datasets/male_names_split.csv", newline="", encoding="utf-8") as names_file:
            return list(csv.DictReader(names_file))

    def roll_candidates(self):
        people = random.sample(self.coach_names, 2)
        self.candidates = [
            {
                "first_name": person["first_name"],
                "last_name": person["last_name"],
                "image": "assets/images/empty_picture.png",
                "role": "Coach",
                "marker": None,
                "overall": random.randint(50, 99),
            }
            for person in people
        ]

    def _lock_coaches(self):
        coaches = [coach.copy() for coach in self.candidates]
        self.game_state.selected_coach = coaches
        self.game_state.roster["coaches"] = coaches

    def update(self, screen, events):
        screen.fill((36, 206, 212))
        Text(480, 55, "Choose Your Coach", 38, True).draw(screen)
        Text(480, 105, "Each coach brings a different overall.", 20, True).draw(screen)

        for index, (card, coach) in enumerate(zip(self.coach_cards, self.candidates)):
            pygame.draw.rect(screen, (255, 255, 255), card, border_radius=12)
            pygame.draw.rect(screen, (24, 123, 151), card, width=3, border_radius=12)
            Text(card.centerx, card.y + 48,
                 f"{coach['first_name']} {coach['last_name']}", 24, True, (31, 48, 58)).draw(screen)
            Text(card.centerx, card.y + 105, f"Overall: {coach['overall']}", 28, True, (24, 123, 151)).draw(screen)
        Text(300, 390, f"Reroll cost: {self.reroll_cost} credits", 18, True).draw(screen)
        Text(660, 390, f"Credits: {self.game_state.coins}", 18, True).draw(screen)

        self.reroll_button.color = (52, 186, 235) if self.game_state.coins >= self.reroll_cost else (90, 90, 90)
        self.reroll_button.draw(screen)
        self.lock_button.draw(screen)

        for event in events:
            if event.type != pygame.MOUSEBUTTONDOWN or event.button != 1:
                continue
            if self.reroll_button.rect.collidepoint(event.pos) and self.game_state.coins >= self.reroll_cost:
                self.game_state.coins -= self.reroll_cost
                self.reroll_cost += 1
                self.roll_candidates()
            elif self.lock_button.rect.collidepoint(event.pos):
                self._lock_coaches()
                return "home"
        return None
