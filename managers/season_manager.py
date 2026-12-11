
class SeasonManager():
    def __init__(self):
        self.current_week = 1
        self.total_weeks = 8
        self.phase = "regular_season"

        self.schedule = [
            "Lincoln",
            "Omaha",
            "Grand Island",
            "Fremont",
            "Hastings",
            "Kearney Catholic",
            "North Platte",
            "Scottsbluff"
        ]
    def get_opponent(self):
        return self.schedule[self.current_week - 1]

    def advance_week(self):
        if self.current_week < self.total_weeks:
            self.current_week += 1
        else:
            self.phase = "postseason"