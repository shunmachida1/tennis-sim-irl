import pygame

from tennis_sim.ui.button import Button
from tennis_sim.ui.container import UIContainer
from tennis_sim.ui.player_card import PlayerCard
from tennis_sim.ui.text import Text
from tennis_sim.managers.roster import fill_missing_player_details, generate_roster


class TeamScene:
    CARD_WIDTH = 190
    CARD_HEIGHT = 140

    def __init__(self, game_state):
        self.game_state = game_state
        self.ui = UIContainer()
        self.ui_elements = []
        self.title = Text(480, 50, "Kearney", 50, True)
        self.back_button = Button(30, 30, 90, 50, "Back")

        self.filter_buttons = {
            "varsity": Button(183, 455, 185, 62, "Varsity", font_size=24),
            "junior varsity": Button(388, 455, 185, 62, "Junior Varsity", font_size=21),
            "coaches": Button(593, 455, 185, 62, "Coaches", font_size=24),
        }
        self.active_filter = "varsity"
        self.selected_player = None
        self.selected_squad = None

        if not self.game_state.roster:
            self.game_state.roster = generate_roster()
        else:
            fill_missing_player_details(self.game_state.roster)

        self.empty_picture = pygame.image.load("assets/images/empty_picture.png")
        self.rosters = {
            "varsity": self._make_player_cards(self.game_state.roster["varsity"], "varsity"),
            "junior varsity": self._make_player_cards(self.game_state.roster["junior varsity"], "junior varsity"),
            "coaches": self._make_coach_cards(self.game_state.roster["coaches"]),
        }

        self.ui_elements.extend([self.title, self.back_button])

    def _make_player_cards(self, players, squad):
        cards = []
        players.sort(key=lambda person: person.get("overall", 0), reverse=True)
        for index, person in enumerate(players):
            row, column = divmod(index, 4)
            x = 48 + column * 217
            y = 125 + row * 158
            card = PlayerCard(
                x, y, self.CARD_WIDTH, self.CARD_HEIGHT,
                person["last_name"], self.empty_picture,
                person["role"], person["marker"]
            )
            card.player_data = person
            card.squad = squad
            card.overall = person.get("overall")
            cards.append(card)
        return cards

    def _make_coach_cards(self, coaches):
        cards = []
        for index, person in enumerate(coaches):
            x = 285 + index * 220
            card = PlayerCard(
                x, 205, self.CARD_WIDTH, self.CARD_HEIGHT,
                person["last_name"], self.empty_picture, "Coach"
            )
            card.overall = person.get("overall")
            cards.append(card)
        return cards

    def refresh_rosters(self):
        self.rosters = {
            "varsity": self._make_player_cards(self.game_state.roster["varsity"], "varsity"),
            "junior varsity": self._make_player_cards(self.game_state.roster["junior varsity"], "junior varsity"),
            "coaches": self._make_coach_cards(self.game_state.roster["coaches"]),
        }

    def handle_events(self, events):
        for event in events:
            if self.back_button.check_click(event):
                return "home"
            for roster_filter, button in self.filter_buttons.items():
                if button.check_click(event):
                    self.active_filter = roster_filter
                    break
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                for card in self.rosters[self.active_filter]:
                    if hasattr(card, "player_data") and card.rect.collidepoint(event.pos):
                        self.selected_player = card.player_data
                        self.selected_squad = card.squad
                        return "player"
        return None

    def update(self, screen, events):
        new_scene = self.handle_events(events)

        screen.fill((36, 206, 212))
        self.ui.draw(screen, self.ui_elements)

        for card in self.rosters[self.active_filter]:
            card.draw(screen)

        for label, squad, center_x in (("Varsity", "varsity", 825), ("Junior Varsity", "junior varsity", 910)):
            players = self.game_state.roster.get(squad, [])
            overall = round(sum(player.get("overall", 0) for player in players) / len(players)) if players else 0
            Text(center_x, 22, label, 14, True).draw(screen)
            circle = pygame.Rect(center_x - 32, 34, 64, 64)
            pygame.draw.ellipse(screen, (24, 123, 151), circle)
            overall_text = pygame.font.SysFont("Arial", 22, bold=True).render(str(overall), True, (255, 255, 255))
            screen.blit(overall_text, overall_text.get_rect(center=circle.center))

        for roster_filter, button in self.filter_buttons.items():
            button.color = (25, 115, 145) if roster_filter == self.active_filter else (52, 186, 235)
            button.draw(screen)

        return new_scene
