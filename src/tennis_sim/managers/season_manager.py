import random


def _generate_opponent_overall():
    maximum = 99 if random.random() < 0.4 else 80
    return random.randint(50, maximum)


def _ensure_team_in_overall_range(team_overalls, minimum=80, maximum=90):
    if any(minimum <= overall <= maximum for overall in team_overalls.values()):
        return
    if team_overalls:
        team = random.choice(list(team_overalls))
        team_overalls[team] = random.randint(minimum, maximum)


class SeasonManager:
    def __init__(self, game_state):
        self.game_state = game_state
        self.team_name = "Kearney"
        self.opponents = [
            "Lincoln",
            "Omaha",
            "Grand Island",
            "Fremont",
            "Hastings",
            "Lexington",
            "North Platte",
            "Scottsbluff",
        ]
        self.teams = [self.team_name] + self.opponents
        self.team_overalls = {team: _generate_opponent_overall() for team in self.opponents}
        _ensure_team_in_overall_range(self.team_overalls)
        self.start_new_season()

    def get_team_overall(self, team):
        if team == self.team_name:
            players = self.game_state.roster.get("varsity", []) if self.game_state.roster else []
            if players:
                return round(sum(player.get("overall", 0) for player in players) / len(players))
            return 0
        return self.team_overalls.get(team, 0)

    def _simulate_school_match(self, first_team, second_team):
        first_overall = self.get_team_overall(first_team)
        second_overall = self.get_team_overall(second_team)
        first_win_probability = 0.5 + (first_overall ** 2 - second_overall ** 2) / 10667
        first_win_probability = max(0.0, min(1.0, first_win_probability))
        return first_team if random.random() < first_win_probability else second_team

    def start_new_season(self):
        teams = self.teams.copy()
        random.shuffle(teams)
        teams.append(None)

        self.schedule = []
        for round_number in range(len(teams) - 1):
            matches = []
            bye_team = None

            for index in range(len(teams) // 2):
                first_team = teams[index]
                second_team = teams[-index - 1]

                if first_team is None:
                    bye_team = second_team
                elif second_team is None:
                    bye_team = first_team
                else:
                    matches.append({
                        "team1": first_team,
                        "team2": second_team,
                        "winner": None,
                    })

            self.schedule.append({"matches": matches, "bye": bye_team})
            teams = [teams[0], teams[-1]] + teams[1:-1]

        kearney_bye_week = 0
        for week_index in range(len(self.schedule)):
            if self.schedule[week_index]["bye"] == self.team_name:
                kearney_bye_week = week_index

        self.schedule = (
            self.schedule[kearney_bye_week + 1:]
            + self.schedule[:kearney_bye_week + 1]
        )

        self.current_week = 1
        self.total_weeks = len(self.schedule)
        self.phase = "regular_season"
        self.team_records = {}
        for team in self.teams:
            self.team_records[team] = {"wins": 0, "losses": 0}

    def get_opponent(self):
        week = self.schedule[self.current_week - 1]
        for match in week["matches"]:
            if match["team1"] == self.team_name:
                return match["team2"]
            if match["team2"] == self.team_name:
                return match["team1"]
        return None

    def record_result(self, won, player_results=None, team_score=None):
        week = self.schedule[self.current_week - 1]
        for match in week["matches"]:
            if match["team1"] == self.team_name:
                if won:
                    winner = self.team_name
                else:
                    winner = match["team2"]
            elif match["team2"] == self.team_name:
                if won:
                    winner = self.team_name
                else:
                    winner = match["team1"]
            else:
                winner = self._simulate_school_match(match["team1"], match["team2"])

            match["winner"] = winner
            if self.team_name in (match["team1"], match["team2"]):
                match["player_results"] = player_results or []
                match["team_score"] = team_score or {"wins": int(won), "losses": int(not won)}
            self.record_team_win(match["team1"], match["team2"], winner)

        if won:
            self.game_state.wins += 1
        else:
            self.game_state.losses += 1

    def record_team_win(self, first_team, second_team, winner):
        if winner == first_team:
            loser = second_team
        else:
            loser = first_team

        self.team_records[winner]["wins"] += 1
        self.team_records[loser]["losses"] += 1

    def simulate_bye_week(self):
        week = self.schedule[self.current_week - 1]
        for match in week["matches"]:
            winner = self._simulate_school_match(match["team1"], match["team2"])
            match["winner"] = winner
            self.record_team_win(match["team1"], match["team2"], winner)

    def advance_week(self):
        if self.current_week < self.total_weeks:
            self.current_week += 1
            if self.get_opponent() is None:
                self.simulate_bye_week()
                self.phase = "postseason"
        else:
            self.phase = "postseason"

    def get_standings(self):
        standings = []
        for team in self.teams:
            record = self.team_records[team]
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
        record = self.team_records[team]
        return record["wins"], record["losses"]

    def to_dict(self):
        return {
            "team_name": self.team_name,
            "opponents": self.opponents,
            "teams": self.teams,
            "schedule": self.schedule,
            "current_week": self.current_week,
            "total_weeks": self.total_weeks,
            "phase": self.phase,
            "team_records": self.team_records,
            "team_overalls": self.team_overalls,
        }

    def load_dict(self, data):
        self.team_name = data["team_name"]
        self.opponents = data["opponents"]
        self.teams = data["teams"]
        self.schedule = data["schedule"]
        self.current_week = data["current_week"]
        self.total_weeks = data["total_weeks"]
        self.phase = data["phase"]
        self.team_records = data["team_records"]
        self.team_overalls = data.get("team_overalls", {team: _generate_opponent_overall() for team in self.opponents})
        _ensure_team_in_overall_range(self.team_overalls)
