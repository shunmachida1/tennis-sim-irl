
class UIContainer:
    def __init__(self):
        self.components = []

    def add(self, component):
        self.components.append(component)

    def handle_events(self, events):
        for event in events:
            for component in self.components:
                component.handle_event(event)

    def draw(self, screen):
        for component in self.components:
            component.draw(screen)