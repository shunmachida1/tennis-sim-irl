import pygame

from tennis_sim.managers.roster import assign_player_roles
from tennis_sim.ui.button import Button
from tennis_sim.ui.text import Text


class PlayerScene:
    SQUAD_CAPACITY = 8

    def __init__(self, game_state):
        self.game_state = game_state
        self.player = None
        self.squad = "varsity"
        self.back_button = Button(30, 30, 90, 50, "Back")
        self.varsity_button = Button(545, 480, 155, 48, "Promote to Varsity", font_size=18)
        self.jv_button = Button(545, 480, 230, 48, "Demote to Junior Varsity", font_size=17)
        self.cut_button = Button(340, 480, 145, 48, "Cut Player", font_size=18)
        self.message = ""

    def set_player(self, player, squad):
        self.player = player
        self.squad = squad
        self.message = ""

    def transfer_player(self, destination):
        if not self.player or destination == self.squad:
            return
        destination_players = self.game_state.roster[destination]
        if len(destination_players) >= self.SQUAD_CAPACITY:
            self.message = f"{destination.title()} is full. Open a spot before moving a player."
            return
        self.game_state.roster[self.squad].remove(self.player)
        destination_players.append(self.player)
        assign_player_roles(self.game_state.roster)
        self.squad = destination
        self.message = ""

    def cut_player(self):
        if self.player:
            self.game_state.roster[self.squad].remove(self.player)
            assign_player_roles(self.game_state.roster)
            self.player = None
            self.message = "Player cut from the team."

    def draw_attributes(self, screen):
        attributes = self.player["attributes"]
        Text(690, 175, "Player Levels", 27, True, (255, 255, 255)).draw(screen)

        for index, attribute in enumerate(("power", "accuracy", "agility", "spin")):
            y = 235 + index * 62
            value = attributes[attribute]
            Text(570, y, attribute.title(), 21, True).draw(screen)
            bar = pygame.Rect(650, y - 12, 210, 22)
            pygame.draw.rect(screen, (23, 136, 160), bar, border_radius=8)
            fill = pygame.Rect(bar.x, bar.y, int(bar.width * value / 100), bar.height)
            pygame.draw.rect(screen, (255, 255, 255), fill, border_radius=8)
            Text(895, y, str(value), 20, True).draw(screen)

    def update(self, screen, events):
        screen.fill((36, 206, 212))
        self.back_button.draw(screen)
        if not self.player:
            Text(480, 250, "Player not found", 30, True).draw(screen)
            return None

        if "Doubles" in self.player.get("role", ""):
            position = "Doubles"
        else:
            position = "Singles"
        full_name = f"{self.player['first_name']} {self.player['last_name']}"
        Text(460, 60, f"{position} - {full_name}", 30, True).draw(screen)
        Text(460, 103, "Junior Varsity" if self.squad == "junior varsity" else "Varsity", 22, True).draw(screen)
        Text(830, 55, "Overall", 18, True).draw(screen)
        Text(830, 88, str(self.player["overall"]), 32, True).draw(screen)

        pygame.draw.line(screen, (255, 255, 255), (470, 165), (470, 450), 2)
        Text(250, 180, "Player Info", 27, True).draw(screen)
        Text(250, 245, "Grade", 21, True).draw(screen)
        Text(250, 280, str(self.player["grade"]), 25, True).draw(screen)
        Text(250, 350, "Record", 21, True).draw(screen)
        record = self.player["record"]
        Text(250, 385, f"{record['wins']}-{record['losses']}", 25, True).draw(screen)

        self.draw_attributes(screen)

        self.cut_button.draw(screen)
        if self.squad == "varsity":
            self.jv_button.draw(screen)
        else:
            self.varsity_button.draw(screen)
        if self.message:
            Text(670, 460, self.message, 16, True, (150, 20, 20)).draw(screen)

        for event in events:
            if self.back_button.check_click(event):
                return "team"
            if self.cut_button.check_click(event):
                self.cut_player()
                return "team"
            if self.squad == "varsity" and self.jv_button.check_click(event):
                self.transfer_player("junior varsity")
            elif self.squad == "junior varsity" and self.varsity_button.check_click(event):
                self.transfer_player("varsity")
        return None
