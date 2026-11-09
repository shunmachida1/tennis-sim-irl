import pygame

class Button():
    def __init__(self, surface, x, y, width, height, text, action):
        self.surface = surface

        self.color = (52, 186, 235)
        self.rect = pygame.Rect(x, y, width, height)

        self.text = text
        self.action = action

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                if self.rect.collidepoint(event.pos):
                    self.action()
                

    def draw(self):
        pygame.draw.rect(self.surface, self.color, self.rect)
