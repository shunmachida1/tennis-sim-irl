
class UIContainer:
    def __init__(self):
        pass

    def draw(self, screen, ui):
        for component in ui:
            component.draw(screen)

    def draw_element(self, element, x, y, screen):
        screen.blit(element, x, y)