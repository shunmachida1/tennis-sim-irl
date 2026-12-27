from ui.button import Button
from ui.text import Text


class DecisionsScene:
    def __init__(self, game_state):
        self.game_state = game_state
        self.back_button = Button(30, 30, 90, 50, "Back")
        self.practice_buttons = {
            hours: Button(330, 190 + index * 75, 300, 55, f"{hours} hour" if hours == 1 else f"{hours} hours", font_size=24)
            for index, hours in enumerate((1, 2, 3))
        }

    def update(self, screen, events):
        action = None
        for event in events:
            if self.back_button.check_click(event):
                action = "home"
            for hours, button in self.practice_buttons.items():
                if button.check_click(event):
                    self.game_state.practice_length = hours
                    if not getattr(self.game_state, "practice_morale_applied", False):
                        morale_drop = {1: 0, 2: 10, 3: 30}[hours]
                        self.game_state.morale = max(0, self.game_state.morale - morale_drop)
                        self.game_state.practice_morale_applied = True

        screen.fill((36, 206, 212))
        self.back_button.draw(screen)
        Text(480, 105, "Practice Length", 36, True).draw(screen)
        for hours, button in self.practice_buttons.items():
            button.color = (25, 115, 145) if self.game_state.practice_length == hours else (52, 186, 235)
            button.draw(screen)
        return action
