import pygame

from scenes.start_scene import StartScene
from scenes.home_scene import HomeScene
from scenes.play_scene import PlayScene
from scenes.team_scene import TeamScene
from scenes.schedule_scene import ScheduleScene

from managers.season_manager import SeasonManager
from game_state import GameState
from scenes.event_scene import EventScene
from managers.event_manager import EventManager

SCREEN_SIZE = (960, 540)

class Game:
    def __init__(self, state=None):
        pygame.init()
        self.screen = pygame.display.set_mode(SCREEN_SIZE, pygame.SCALED | pygame.RESIZABLE)
        pygame.display.set_caption("Tennis Sim IRL")

        self.clock = pygame.time.Clock()
        self.running = True

        self.scene = "main"

        self.game_state = state or GameState()
        self.season = SeasonManager(self.game_state)
        self.event_manager = EventManager()
        self.event = EventScene(self.game_state, self.event_manager)

        self.main = StartScene()
        self.home = HomeScene(self.game_state, self.season)
        self.play = PlayScene(self.game_state, self.season)
        self.team = TeamScene()
        self.schedule_scene = ScheduleScene(self.game_state, self.season)

    def check_scene(self, events):
        if self.scene == "main":
            new_scene = self.main.update(self.screen, events)
        elif self.scene == "home":
            new_scene = self.home.update(self.screen, events)
        elif self.scene == "play":
            new_scene = self.play.update(self.screen, events)
        elif self.scene == "team":
            new_scene = self.team.update(self.screen, events)
        elif self.scene == "schedule":
            new_scene = self.schedule_scene.update(self.screen, events)
        elif self.scene == "event":
            new_scene = self.event.update(self.screen, events)
        if new_scene:
            if new_scene == "before_event":
                self.play.begin_match(self.season.get_opponent())
                if self.event_manager.should_trigger_event():
                    self.event.begin("before", "play")
                    self.scene = "event"
                else:
                    self.scene = "play"
            elif new_scene == "after_event":
                self.season.advance_week()
                if self.event_manager.should_trigger_event():
                    self.event.begin("after", "home")
                    self.scene = "event"
                else:
                    self.scene = "home"
            elif new_scene == "home" and self.scene == "main":
                self.game_state.reset()
                self.season.start_new_season()
                self.schedule_scene.view_week = 1
                self.scene = "home"
            elif new_scene == "schedule":
                self.schedule_scene.view_week = self.season.current_week
                self.scene = "schedule"
            else:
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
