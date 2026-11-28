
class UIContainer:
    def __init__(self):
        pass

    def draw(self, screen, buttons):
        for component in buttons:
            component.draw(screen)