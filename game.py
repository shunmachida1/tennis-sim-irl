import pygame
import sys

from scenes.main_scene import MainScene
from scenes.home_scene import HomeScene

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((960, 540))
        pygame.display.set_caption("Tennis Simulator IRL")

        self.clock = pygame.time.Clock()
        self.running = True

        self.scenes = {'main': MainScene(self), 'home': HomeScene(self)}


    def run(self):
        while self.running:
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