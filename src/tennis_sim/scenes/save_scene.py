from tennis_sim.ui.button import Button
from tennis_sim.ui.text import Text


class SaveScene:
    SAVES_PER_PAGE = 5

    def __init__(self, save_manager):
        self.save_manager = save_manager
        self.page = 0
        self.new_game_button = Button(365, 465, 230, 55, "New Game", font_size=26)
        self.back_button = Button(50, 50, 110, 70, "Back")
        self.previous_button = Button(225, 465, 130, 55, "Previous Page", font_size=18)
        self.next_button = Button(615, 465, 130, 55, "Next Page", font_size=18)

    def update(self, screen, events):
        screen.fill((36, 206, 212))
        Text(480, 55, "Load Game", 42, True).draw(screen)

        saves = self.save_manager.list_saves()
        page_count = max(1, (len(saves) + self.SAVES_PER_PAGE - 1) // self.SAVES_PER_PAGE)
        self.page = min(self.page, page_count - 1)
        start = self.page * self.SAVES_PER_PAGE
        visible_saves = saves[start:start + self.SAVES_PER_PAGE]
        save_buttons = []

        if not saves:
            Text(480, 150, "No saved games yet. Start a new season.", 23, True).draw(screen)
        else:
            for row, filename in enumerate(visible_saves):
                save = self.save_manager.load(filename)
                game_state = save["game_state"]
                season = save["season"]
                label = (
                    f"{filename[:-5]}    Week {season['current_week']}    "
                    f"{season['team_records'][season['team_name']]['wins']}-"
                    f"{season['team_records'][season['team_name']]['losses']}    "
                    f"Popularity {game_state['popularity']}"
                )
                button = Button(215, 120 + row * 64, 530, 52, label, font_size=18)
                button.draw(screen)
                save_buttons.append((button, filename))

        if self.page > 0:
            self.previous_button.draw(screen)
        if self.page + 1 < page_count:
            self.next_button.draw(screen)
        self.new_game_button.draw(screen)
        self.back_button.draw(screen)

        for event in events:
            if self.back_button.check_click(event):
                return "main"
            if self.new_game_button.check_click(event):
                return "new_game"
            if self.previous_button.check_click(event) and self.page > 0:
                self.page -= 1
            if self.next_button.check_click(event) and self.page + 1 < page_count:
                self.page += 1
            for button, filename in save_buttons:
                if button.check_click(event):
                    return f"load_save:{filename}"
        return None
