import pygame

from ui.container import UIContainer
from ui.button import Button

class HomeScene:
    def __init__(self):
        self.ui = UIContainer()
        self.buttons = []


    def update(self, screen, events):
        screen.fill((0, 0, 0))
        return None