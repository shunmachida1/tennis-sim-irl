import pygame


class PlayerCard:
    def __init__(self, x, y, width, height, last_name, image, role=None, marker=None):
        self.rect = pygame.Rect(x, y, width, height)
        self.last_name = last_name
        self.role = role
        self.marker = marker
        self.overall = None
        self.image = pygame.transform.scale(image, (72, 72))
        self.name_font = pygame.font.SysFont("Arial", 22, bold=True)
        self.role_font = pygame.font.SysFont("Arial", 15)

    def draw(self, screen):
        pygame.draw.rect(screen, (255, 255, 255), self.rect, border_radius=10)
        pygame.draw.rect(screen, (24, 123, 151), self.rect, width=2, border_radius=10)

        image_rect = self.image.get_rect(
            center=(self.rect.centerx, self.rect.y + 48)
        )
        screen.blit(self.image, image_rect)

        if self.marker: # Marker is D or S (doubles or singles)
            badge = pygame.Rect(self.rect.x + 9, self.rect.y + 9, 28, 28)
            pygame.draw.rect(screen, (24, 123, 151), badge, border_radius=6)
            marker_surface = pygame.font.SysFont("Arial", 18, bold=True).render(
                self.marker, True, (255, 255, 255)
            )
            screen.blit(marker_surface, marker_surface.get_rect(center=badge.center))

        if self.overall is not None:
            overall_surface = pygame.font.SysFont("Arial", 16, bold=True).render(
                str(self.overall), True, (255, 255, 255)
            )
            overall_badge = pygame.Rect(self.rect.right - 43, self.rect.y + 9, 34, 28)
            pygame.draw.rect(screen, (24, 123, 151), overall_badge, border_radius=6)
            screen.blit(overall_surface, overall_surface.get_rect(center=overall_badge.center))

        name_surface = self.name_font.render(self.last_name, True, (31, 48, 58))
        name_rect = name_surface.get_rect(
            center=(self.rect.centerx, self.rect.y + 103)
        )
        screen.blit(name_surface, name_rect)

        if self.role:
            role_surface = self.role_font.render(self.role, True, (70, 96, 107))
            role_rect = role_surface.get_rect(
                center=(self.rect.centerx, self.rect.bottom - 17)
            )
            screen.blit(role_surface, role_rect)
