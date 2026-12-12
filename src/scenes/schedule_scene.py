from ui.button import Button
from ui.text import Text


class ScheduleScene:
    def __init__(self, game_state, season):
        self.game_state = game_state
        self.season = season
        self.back_button = Button(50, 50, 100, 70, "Back")

    def update(self, screen, events):
        screen.fill((36, 206, 212))
        Text(480, 55, "Season Schedule", 42, True).draw(screen)
        Text(
            480,
            105,
            f"Your Team: {self.game_state.wins}-{self.game_state.losses}",
            24,
            True,
        ).draw(screen)

        Text(185, 155, "Week", 20, True).draw(screen)
        Text(480, 155, "Team", 20, True).draw(screen)
        Text(760, 155, "Record", 20, True).draw(screen)
        for index, team in enumerate(self.season.schedule):
            week = index + 1
            wins, losses = self.season.get_team_record(team)
            status = f"{wins}-{losses}"
            color = (255, 255, 255)
            if week == self.season.current_week and self.season.phase != "postseason":
                color = (255, 230, 120)
            y = 190 + index * 31
            Text(185, y, str(week), 19, True, color).draw(screen)
            Text(480, y, team, 19, True, color).draw(screen)
            Text(760, y, status, 19, True, color).draw(screen)

        self.back_button.draw(screen)
        for event in events:
            if self.back_button.check_click(event):
                return "home"
        return None
