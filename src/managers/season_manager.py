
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
        standings = []
        standings.append({
            "team": "Your Team",
            "wins": self.game_state.wins,
            "losses": self.game_state.losses,
        })

        for team in self.opponent_records:
            record = self.opponent_records[team]
            standings.append({
                "team": team,
                "wins": record["wins"],
                "losses": record["losses"],
            })

        for first_index in range(len(standings) - 1):
            for second_index in range(first_index + 1, len(standings)):
                first_team = standings[first_index]
                second_team = standings[second_index]
                should_swap = False

                if first_team["wins"] < second_team["wins"]:
                    should_swap = True
                elif first_team["wins"] == second_team["wins"]:
                    if first_team["losses"] > second_team["losses"]:
                        should_swap = True
                    elif first_team["losses"] == second_team["losses"]:
                        if first_team["team"] > second_team["team"]:
                            should_swap = True

                if should_swap:
                    standings[first_index] = second_team
                    standings[second_index] = first_team

        return standings

    def get_team_record(self, team):
        if team == "Your Team":
            return self.game_state.wins, self.game_state.losses
        record = self.opponent_records[team]
        return record["wins"], record["losses"]
