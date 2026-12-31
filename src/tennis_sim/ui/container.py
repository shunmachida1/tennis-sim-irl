
class UIContainer:
    def __init__(self):
        pass

    def draw(self, screen, ui):
        for component in ui:
            component.draw(screen)
