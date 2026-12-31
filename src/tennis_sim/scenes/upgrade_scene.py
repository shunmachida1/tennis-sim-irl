import random

import pygame

from tennis_sim.ui.button import Button
from tennis_sim.ui.text import Text


class UpgradeScene:
    def __init__(self, game_state):
        self.game_state = game_state
        self.continue_button = Button(405, 475, 150, 48, "Continue", font_size=22)
        self.results = []

    def begin(self):
        players = self.game_state.roster.get("varsity", []) if self.game_state.roster else []
        hours = getattr(self.game_state, "practice_length", 1)
        coach_overall = self._average_coach_overall()
        if hours == 3:
            upgrade_count = 6
        elif hours == 2:
            upgrade_count = 4
        else:
            upgrade_count = random.choice((1, 2))

        upgraded_players = random.sample(players, min(upgrade_count, len(players)))
        self.results = []
        for player in upgraded_players:
            old_overall = player.get("overall", 0)
            attribute_names = list(player.get("attributes", {}))
            if not attribute_names:
                continue
            increase_min, increase_max = self._attribute_increase_range(coach_overall)
            changed_attributes = random.sample(attribute_names, random.randint(1, len(attribute_names)))
            increases = {}
            for attribute in changed_attributes:
                increase = random.randint(increase_min, increase_max)
                player["attributes"][attribute] = min(99, player["attributes"][attribute] + increase)
                increases[attribute] = increase

            player["overall"] = sum(player["attributes"].values()) // len(player["attributes"])
            name = f"{player.get('first_name', '')} {player.get('last_name', '')}".strip()
            changes = ", ".join(f"{attribute.title()} +{amount}" for attribute, amount in increases.items())
            self.results.append(
                f"{name}: OVR {old_overall} -> {player['overall']} ({changes})"
            )

    def _average_coach_overall(self):
        coaches = getattr(self.game_state, "selected_coach", None)
        if isinstance(coaches, dict):
            coaches = [coaches]
        if not coaches:
            coaches = self.game_state.roster.get("coaches", []) if self.game_state.roster else []
        overalls = [coach.get("overall") for coach in coaches if coach.get("overall") is not None]
        return sum(overalls) / len(overalls) if overalls else 50

    @staticmethod
    def _attribute_increase_range(coach_overall):
        if coach_overall >= 90:
            return 4, 7
        if coach_overall >= 80:
            return 0, 7
        if coach_overall >= 60:
            return 0, 5
        return 0, 3

    def update(self, screen, events):
        screen.fill((26, 39, 64))
        Text(480, 55, "PLAYER UPGRADES", 24, True, (255, 210, 85)).draw(screen)
        Text(480, 115, "Some of your players upgraded!", 32, True).draw(screen)

        if not self.results:
            Text(480, 220, "No varsity players were available to upgrade.", 20, True).draw(screen)
        else:
            start_y = 190 if len(self.results) <= 4 else 160
            spacing = 38 if len(self.results) <= 4 else 42
            for index, result in enumerate(self.results):
                Text(480, start_y + index * spacing, result, 18, True).draw(screen)

        self.continue_button.draw(screen)
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if self.continue_button.rect.collidepoint(event.pos):
                    return "home"
        return None
