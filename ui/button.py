import pygame

class Button():
    def __init__(self, x, y, width, height, text):

        self.color = (52, 186, 235)
        self.rect = pygame.Rect(x, y, width, height)

        self.text = text

    def check_click(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                if self.rect.collidepoint(event.pos):
                    return True
        return False   

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)
