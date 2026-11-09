import pygame
import sys

from scenes.main_scene import MainScene

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((960, 540))
        self.clock = pygame.time.Clock()

        self.scenes = {'main': self.main_scene, 'select': self.select_scene}


    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            pygame.display.update()
            self.clock.tick(60)

    def change_scene(self, scene):
        self.scene = scene

if __name__ == '__main__':
    game = Game()
    game.run()