import pygame

class Text:
    def __init__(self, x, y, text, font_size, center=False, color=(255, 255, 255)):
        self.x = x
        self.y = y
        self.text = text
        self.font_size = font_size
        self.color = color
        self.center = center

        self.font = pygame.font.SysFont("Arial", self.font_size)
        self.text_surface = self.font.render(self.text, True, self.color)

        if self.center:
            self.text_surface_rect = self.text_surface.get_rect(center=(self.x, self.y))

        else:
            self.text_surface_rect = self.text_surface.get_rect(center=(self.x, self.y))

    def draw(self, screen):
        screen.blit(self.text_surface, self.text_surface_rect)
