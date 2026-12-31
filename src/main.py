import random

import pygame


from tennis_sim.managers.game_state import GameState

from tennis_sim.managers.event_manager import EventManager
from tennis_sim.managers.season_manager import SeasonManager
from tennis_sim.managers.save_manager import SaveManager

from tennis_sim.scenes.event_scene import EventScene
from tennis_sim.scenes.decisions_scene import DecisionsScene
from tennis_sim.scenes.home_scene import HomeScene
from tennis_sim.scenes.play_scene import PlayScene
from tennis_sim.scenes.player_scene import PlayerScene
from tennis_sim.scenes.save_scene import SaveScene
from tennis_sim.scenes.schedule_scene import ScheduleScene
from tennis_sim.scenes.start_scene import StartScene
from tennis_sim.scenes.team_scene import TeamScene
from tennis_sim.scenes.upgrade_scene import UpgradeScene
from tennis_sim.scenes.coach_selection_scene import CoachSelectionScene


SCREEN_SIZE = (960, 540)


class Game:
    def __init__(self, state=None):
        pygame.init()
        self.screen = pygame.display.set_mode(SCREEN_SIZE, pygame.SCALED | pygame.RESIZABLE)
        pygame.display.set_caption("Tennis Sim IRL")

        self.clock = pygame.time.Clock()
        self.running = True
        self.scene = "main"
        self.game_state = state if state is not None else GameState()
        self.season = SeasonManager(self.game_state)
        self.event_manager = EventManager()
        self.upgrade_scene = UpgradeScene(self.game_state)
        self.save_manager = SaveManager()
        self.active_save = None

        self.main = StartScene()
        self.save_scene = SaveScene(self.save_manager)
        self._build_game_scenes()

    def _build_game_scenes(self):
        self.home = HomeScene(self.game_state, self.season)
        self.play = PlayScene(self.game_state, self.season)
        self.team = TeamScene(self.game_state)
        self.decisions_scene = DecisionsScene(self.game_state)
        self.player_scene = PlayerScene(self.game_state)
        self.schedule_scene = ScheduleScene(self.game_state, self.season)
        self.event = EventScene(self.game_state, self.event_manager)

    def start_new_game(self):
        self.game_state.reset()
        self.season = SeasonManager(self.game_state)
        self.event_manager = EventManager()
        self.upgrade_scene = UpgradeScene(self.game_state)
        self.active_save = self.save_manager.new_slot()
        self._build_game_scenes()
        self.coach_selection = CoachSelectionScene(self.game_state)
        self.scene = "coach_selection"

    def load_game(self, filename):
        save_data = self.save_manager.load(filename)
        self.game_state = GameState()
        self.game_state.__dict__.update(save_data["game_state"])
        self.game_state.__dict__.setdefault("practice_length", 1)
        self.game_state.__dict__.setdefault("practice_morale_applied", False)
        self.season = SeasonManager(self.game_state)
        self.season.load_dict(save_data["season"])
        self.event_manager = EventManager()
        self.upgrade_scene = UpgradeScene(self.game_state)
        self._build_game_scenes()

        play_data = save_data.get("play", {})
        self.play.opponent = play_data.get("opponent", "")
        self.schedule_scene.view_week = save_data.get("schedule_view_week", self.season.current_week)
        team_filter = save_data.get("team_filter", "varsity")
        if team_filter in self.team.rosters:
            self.team.active_filter = team_filter

        event_data = save_data.get("event", {})
        if event_data.get("event"):
            self.event.event = event_data["event"]
            self.event.timing = event_data.get("timing")
            self.event.return_scene = event_data.get("return_scene", "home")

        selected_player = save_data.get("selected_player")
        if selected_player:
            squad = selected_player["squad"]
            saved_player = selected_player["player"]
            self.team.selected_squad = squad
            self.team.selected_player = next(
                (
                    player for player in self.game_state.roster.get(squad, [])
                    if player["first_name"] == saved_player["first_name"]
                    and player["last_name"] == saved_player["last_name"]
                ),
                saved_player,
            )
            self.player_scene.set_player(self.team.selected_player, squad)

        self.active_save = filename
        self.scene = save_data.get("scene", "home")
        
        self.scene = "home"

    def save_active_game(self):
        if not self.active_save:
            return
        payload = {
            "game_state": self.game_state.__dict__,
            "season": self.season.to_dict(),
            "scene": self.scene,
            "play": {"opponent": self.play.opponent},
            "schedule_view_week": self.schedule_scene.view_week,
            "team_filter": self.team.active_filter,
            "selected_player": (
                {
                    "player": self.team.selected_player,
                    "squad": self.team.selected_squad,
                }
                if self.team.selected_player else None
            ),
            "event": {
                "event": self.event.event,
                "timing": self.event.timing,
                "return_scene": self.event.return_scene,
            },
        }
        self.save_manager.save(self.active_save, payload)

    def check_scene(self, events):
        if self.scene == "main":
            new_scene = self.main.update(self.screen, events)
            if new_scene:
                self.scene = new_scene
            return

        if self.scene == "saves":
            action = self.save_scene.update(self.screen, events)
            if action == "new_game":
                self.start_new_game()
            elif action == "main":
                self.scene = "main"
            elif action and action.startswith("load_save:"):
                self.load_game(action.split(":", 1)[1])
            return

        if self.scene == "home":
            new_scene = self.home.update(self.screen, events)
        elif self.scene == "play":
            new_scene = self.play.update(self.screen, events)
        elif self.scene == "team":
            new_scene = self.team.update(self.screen, events)
        elif self.scene == "decisions":
            new_scene = self.decisions_scene.update(self.screen, events)
        elif self.scene == "player":
            new_scene = self.player_scene.update(self.screen, events)
        elif self.scene == "schedule":
            new_scene = self.schedule_scene.update(self.screen, events)
        elif self.scene == "event":
            new_scene = self.event.update(self.screen, events)
        elif self.scene == "upgrade":
            new_scene = self.upgrade_scene.update(self.screen, events)
        elif self.scene == "coach_selection":
            new_scene = self.coach_selection.update(self.screen, events)
        else:
            return

        if not new_scene:
            return
        if new_scene == "before_event":
            self.play.begin_match(self.season.get_opponent())
            if self.event_manager.should_trigger_event():
                self.event.begin("before", "play")
                self.scene = "event"
            else:
                self.scene = "play"
        elif new_scene == "after_event":
            self.season.advance_week()
            morale_drop = {1: 0, 2: 10, 3: 20}.get(self.game_state.practice_length, 0)
            self.game_state.morale = max(0, self.game_state.morale - morale_drop)
            upgrade_chance = {1: 0.3, 2: 0.4, 3: 0.5}.get(self.game_state.practice_length, 0.3)
            if random.random() < upgrade_chance:
                self.upgrade_scene.begin()
                self.scene = "upgrade"
            elif self.event_manager.should_trigger_event():
                self.event.begin("after", "home")
                self.scene = "event"
            else:
                self.scene = "home"
        elif new_scene == "schedule":
            self.schedule_scene.view_week = self.season.current_week
            self.scene = "schedule"
        elif new_scene == "home" and self.scene == "coach_selection":
            self.team.refresh_rosters()
            self.scene = "home"
        elif new_scene == "player":
            self.player_scene.set_player(self.team.selected_player, self.team.selected_squad)
            self.scene = "player"
        elif new_scene == "team" and self.scene == "player":
            self.team.selected_player = self.player_scene.player
            self.team.selected_squad = self.player_scene.squad if self.player_scene.player else None
            if self.player_scene.player:
                self.team.active_filter = self.player_scene.squad
            self.team.refresh_rosters()
            self.scene = "team"
        elif new_scene == "main" and self.scene == "home":
            self.save_active_game()
            self.scene = "main"
        else:
            self.scene = new_scene

    def run(self):
        while self.running:
            events = pygame.event.get()
            for event in events:
                if event.type == pygame.QUIT:
                    self.running = False

            if self.running:
                self.check_scene(events)
                pygame.display.update()
                self.clock.tick(60)

        self.save_active_game()
        pygame.quit()


if __name__ == "__main__":
    Game(GameState()).run()
