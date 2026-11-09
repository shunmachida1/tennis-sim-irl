import pygame

class Button():
    def __init__(self, x, y, width, height, text, action):

        self.color = (52, 186, 235)
        self.rect = pygame.Rect(x, y, width, height)

        self.text = text
        self.action = action

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                if self.rect.collidepoint(event.pos):
                    self.action()
                

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)
