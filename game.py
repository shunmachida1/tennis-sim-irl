import pygame
import sys

from scenes.main_scene import MainScene
from scenes.home_scene import HomeScene
from scenes.play_scene import PlayScene
from scenes.team_scene import TeamScene
from game_state import GameState

SCREEN_SIZE = (960, 540)

class Game:
    def __init__(self, state=None):
        pygame.init()
        self.screen = pygame.display.set_mode(SCREEN_SIZE, pygame.SCALED | pygame.RESIZABLE)
        pygame.display.set_caption("Tennis Sim IRL")

        self.clock = pygame.time.Clock()
        self.running = True

        self.scene = "main"

        self.game_state = state

        self.main = MainScene()
        self.home = HomeScene(game_state)
        self.play = PlayScene(game_state)
        self.team = TeamScene()

        print(self.game_state.popularity)

    def check_scene(self, events):
        if self.scene == "main":
            new_scene = self.main.update(self.screen, events)
        elif self.scene == "home":
            new_scene = self.home.update(self.screen, events)
        elif self.scene == "play":
            new_scene = self.play.update(self.screen, events)
        elif self.scene == "team":
            new_scene = self.team.update(self.screen, events)
        if new_scene:
            self.scene = new_scene           

    def run(self):
        while self.running:
            events = pygame.event.get()
            

            for event in events:
                if event.type == pygame.QUIT:
                    self.running = False

            self.check_scene(events)

            pygame.display.update()
            self.clock.tick(60)

game_state = GameState()
game = Game(game_state)
game.run()