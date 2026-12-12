
import random


class SeasonManager():
    def __init__(self, game_state):
        self.game_state = game_state
        self.opponents = [
            "Lincoln",
            "Omaha",
            "Grand Island",
            "Fremont",
            "Hastings",
            "Kearney Catholic",
            "North Platte",
            "Scottsbluff"
        ]

        self.start_new_season()

    def start_new_season(self):
        self.current_week = 1
        self.total_weeks = len(self.opponents)
        self.phase = "regular_season"
        self.schedule = self.opponents.copy()
        random.shuffle(self.schedule)
        self.opponent_records = {team: {"wins": 0, "losses": 0} for team in self.schedule}

    def get_opponent(self):
        return self.schedule[self.current_week - 1]

    def advance_week(self):
        if self.current_week < self.total_weeks:
            self.current_week += 1
        else:
            self.phase = "postseason"

    def record_result(self, won):
        opponent = self.get_opponent()
        if won:
            self.game_state.wins += 1
            self.opponent_records[opponent]["losses"] += 1
        else:
            self.game_state.losses += 1
            self.opponent_records[opponent]["wins"] += 1

    def get_standings(self):
        standings = [{
            "team": "Your Team",
            "wins": self.game_state.wins,
            "losses": self.game_state.losses,
        }]
        standings.extend(
            {"team": team, **record}
            for team, record in self.opponent_records.items()
        )
        return sorted(standings, key=lambda row: (-row["wins"], row["losses"], row["team"]))

    def get_team_record(self, team):
        if team == "Your Team":
            return self.game_state.wins, self.game_state.losses
        record = self.opponent_records[team]
        return record["wins"], record["losses"]
