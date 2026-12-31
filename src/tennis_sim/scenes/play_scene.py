import random

from tennis_sim.ui.button import Button
from tennis_sim.ui.text import Text


class PlayScene:
    def __init__(self, game_state, season):
        self.game_state = game_state
        self.season = season
        self.continue_button = Button(405, 475, 150, 48, "Continue", font_size=22)
        self.opponent = ""
        self.results = []
        self.team_wins = 0
        self.team_losses = 0
        self.simulated = False

    def begin_match(self, opponent=None):
        self.opponent = opponent or "your opponent"
        self.results = []
        self.team_wins = self.team_losses = 0
        self.simulated = False
        self.simulate_match()

    @staticmethod
    def _play_sets(probability):
        player_sets = opponent_sets = 0
        scores = []
        while player_sets < 2 and opponent_sets < 2:
            player_won = random.random() < probability
            if player_won:
                player_sets += 1
                scores.append(f"6-{random.randint(0, 4)}")
            else:
                opponent_sets += 1
                scores.append(f"{random.randint(0, 4)}-6")
        return player_sets > opponent_sets, ", ".join(scores)

    def _simulate_unit(self, players, opposing_overall):
        player_overall = sum(player.get("overall", 0) for player in players) / len(players)
        total = player_overall + opposing_overall
        probability = player_overall / total if total else 0.5
        won, score = self._play_sets(probability)
        result = {"players": [f"{p['first_name']} {p['last_name']}" for p in players],
                  "won": won, "score": score, "opponent_overall": round(opposing_overall)}
        for player in players:
            player.setdefault("record", {"wins": 0, "losses": 0})
            player["record"]["wins" if won else "losses"] += 1
            role = player.get("role", "")
            display_name = f"{role} {player['first_name']} {player['last_name']}".strip()
            self.results.append({"name": display_name,
                                 "role": role, "won": won, "score": score})
        if won:
            self.team_wins += 1
        else:
            self.team_losses += 1
        return result

    def simulate_match(self):
        varsity = self.game_state.roster.get("varsity", []) if self.game_state.roster else []
        school_overall = self.season.get_team_overall(self.opponent)
        singles = sorted((p for p in varsity if "Singles" in p.get("role", "")),
                         key=lambda p: int(p.get("role", "#99").split("#", 1)[-1].split()[0]) if p.get("role", "").startswith("#") else 99)
        doubles = {}
        for player in varsity:
            role = player.get("role", "")
            if "Doubles" in role:
                pair = role.split("#", 1)[-1].split()[0] if "#" in role else "1"
                doubles.setdefault(pair, []).append(player)

        match_results = []
        for rank, player in enumerate(singles[:2], start=1):
            opposing_overall = school_overall + (5 if rank == 1 else 3)
            match_results.append(self._simulate_unit([player], opposing_overall))
        for pair in sorted(doubles, key=lambda value: int(value)):
            players = doubles[pair]
            if len(players) == 2:
                match_results.append(self._simulate_unit(players, school_overall))

        self.simulated = True
        self.season.record_result(self.team_wins > self.team_losses, match_results,
                                  {"wins": self.team_wins, "losses": self.team_losses})
        if self.team_wins > self.team_losses:
            self.game_state.popularity = min(100, self.game_state.popularity + random.randint(10, 20))
            self.game_state.morale = min(100, self.game_state.morale + random.randint(10, 30))
        else:
            self.game_state.popularity = max(0, self.game_state.popularity - random.randint(5, 15))
            self.game_state.morale = max(0, self.game_state.morale - random.randint(10, 30))

    def update(self, screen, events):
        screen.fill((36, 206, 212))
        team_overall = self.season.get_team_overall(self.season.team_name)
        opponent_overall = self.season.get_team_overall(self.opponent)
        Text(480, 52,
             f"Kearney (OVR {team_overall}) vs. {self.opponent} (OVR {opponent_overall})",
             27, True).draw(screen)
        Text(480, 96, f"Team result: {self.team_wins} wins - {self.team_losses} losses", 24, True).draw(screen)
        team_won = self.team_wins > self.team_losses
        Text(105, 105, "W" if team_won else "L", 76, True,
             (20, 135, 45) if team_won else (170, 25, 25)).draw(screen)
        groups = {"singles": [], "#1 Doubles Pair": [], "#2 Doubles Pair": [], "#3 Doubles Pair": []}
        for result in self.results:
            role = result.get("role", "")
            group = "singles" if "Singles" in role else next(
                (key for key in groups if key != "singles" and role.startswith(key)), None
            )
            if group:
                groups[group].append(result)

        placements = (("singles", 265, 145), ("#1 Doubles Pair", 265, 275),
                      ("#2 Doubles Pair", 705, 145), ("#3 Doubles Pair", 705, 275))
        for group, center_x, top_y in placements:
            results = groups[group]
            if not results:
                continue
            heading = "Singles" if group == "singles" else group
            Text(center_x, top_y, heading, 20, True).draw(screen)
            if group == "singles":
                for index, result in enumerate(results):
                    mark = "W" if result["won"] else "L"
                    Text(center_x, top_y + 34 + index * 35,
                         f"{result['name']} -- {mark}, {result['score']}", 15, True).draw(screen)
            else:
                for index, result in enumerate(results):
                    player_name = result["name"].removeprefix(f"{group} ")
                    Text(center_x, top_y + 30 + index * 22, player_name, 15, True).draw(screen)
                result = results[0]
                mark = "W" if result["won"] else "L"
                Text(center_x, top_y + 82, f"{mark}, {result['score']}", 15, True).draw(screen)
        self.continue_button.draw(screen)
        for event in events:
            if self.continue_button.check_click(event):
                return "after_event"
        return None
