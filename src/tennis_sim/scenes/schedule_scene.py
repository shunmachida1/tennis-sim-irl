from tennis_sim.ui.button import Button
from tennis_sim.ui.text import Text


class ScheduleScene:
    def __init__(self, game_state, season):
        self.game_state = game_state
        self.season = season
        self.view_week = 1
        self.back_button = Button(50, 50, 100, 70, "Back")
        self.previous_button = Button(280, 450, 150, 55, "Previous")
        self.next_button = Button(530, 450, 150, 55, "Next")

    def draw_record(self, screen, team, x, y):
        wins, losses = self.season.get_team_record(team)
        color = (255, 255, 0) if team == self.season.team_name else (255, 255, 255)
        overall = self.season.get_team_overall(team)
        Text(x, y, f"{team} (OVR {overall}) ({wins}-{losses})", 19, True, color).draw(screen)

    def draw_week(self, screen):
        week = self.season.schedule[self.view_week - 1]
        Text(480, 145, f"Week {self.view_week} of {self.season.total_weeks}", 26, True).draw(screen)

        for index, match in enumerate(week["matches"]):
            y = 195 + index * 52
            self.draw_record(screen, match["team1"], 245, y)
            Text(480, y, "vs", 19, True).draw(screen)
            self.draw_record(screen, match["team2"], 710, y)

            if match["winner"] is None:
                result = "Scheduled"
            else:
                score = match.get("team_score")
                result = (f"Winner: {match['winner']} ({score['wins']}-{score['losses']})"
                          if score else f"Winner: {match['winner']}")
            Text(480, y + 23, result, 16, True, (255, 230, 120)).draw(screen)

        if week["bye"] is not None:
            bye_color = (255, 255, 0) if week["bye"] == self.season.team_name else (255, 255, 255)
            Text(480, 420, f"Bye week: {week['bye']}", 18, True, bye_color).draw(screen)

    def update(self, screen, events):
        screen.fill((36, 206, 212))
        Text(480, 55, "Kearney Season Schedule", 42, True).draw(screen)
        wins, losses = self.season.get_team_record(self.season.team_name)
        Text(480, 100, f"Kearney Record: {wins}-{losses}", 22, True).draw(screen)
        self.draw_week(screen)

        self.back_button.draw(screen)
        if self.view_week > 1:
            self.previous_button.draw(screen)
        if self.view_week < self.season.total_weeks:
            self.next_button.draw(screen)

        for event in events:
            if self.back_button.check_click(event):
                return "home"
            if self.previous_button.check_click(event) and self.view_week > 1:
                self.view_week -= 1
            if self.next_button.check_click(event) and self.view_week < self.season.total_weeks:
                self.view_week += 1
        return None
