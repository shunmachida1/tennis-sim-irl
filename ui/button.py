import pygame

class Button:
    def __init__(self, x, y, width, height, text, font="Arial",font_size=20):

        self.color = (52, 186, 235)
        self.rect = pygame.Rect(x, y, width, height)

        self.text = text
        self.font = pygame.font.SysFont(font, font_size)

        self.text_surface = self.font.render(self.text, True, (255, 255, 255))
        self.text_surface_rect = self.text_surface.get_rect(center=self.rect.center)

    def check_click(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                if self.rect.collidepoint(event.pos):
                    return True
        return False   

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)
        screen.blit(self.text_surface, self.text_surface_rect)
